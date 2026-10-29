"""Offline tests for Requirements metrics (RCR, RSI and FRTC).

Use Python 3.10+ in your virtual environment. From the repository root:
    python -m pip install -r requirements.txt  # First-time setup only.
    python -m pytest tests/requirements_metrics -q

Sample JSON inputs are included in the fixtures/ folder beside this file.
GitHub API calls are mocked; no token, network access or manual JSON is needed.
The tests check metric rules, API collection, CLI entrypoints and reports.
"""

from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from unittest.mock import Mock
from urllib.error import HTTPError

import pytest


ROOT = Path(__file__).resolve().parents[2]
MODULE_PATH = ROOT / "helper-scripts" / "requirements_metrics.py"
SPEC = importlib.util.spec_from_file_location("requirements_metrics_under_test", MODULE_PATH)
metrics = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(metrics)
FIXTURE = Path(__file__).parent / "fixtures" / "demo_snapshot.json"


def issue(number=1, body=None, labels=None, **extra):
    """A normal three-field requirement, overridable per test."""
    if body is None:
        body = ("## Stakeholder(s)\nCustomers\n## Requirements\n"
                "### Functional\nThe system shall reject an unknown seller ID.\n"
                "## Implementation\nAdd validation and tests.")
    return {"number": number, "body": body,
            "labels": ["Requirement"] if labels is None else labels, **extra}


def snapshot(issues=None, pulls=None, **extra):
    return {"schema_version": 1, "repository": "Eagle-10/565-Marketplace-Eagle10",
            "captured_at": "2026-10-19T13:17:00+00:00", "issues_complete": True,
            "links_complete": True, "issues": [issue()] if issues is None else issues,
            "pull_requests": [] if pulls is None else pulls, "warnings": [], **extra}


def with_requirement(text, kind="Functional"):
    return (f"## Stakeholder(s)\nCustomers\n## Requirements\n### {kind}\n{text}\n"
            "## Implementation\nUse Flask. This might be an implementation suggestion.")


def linked_pr(number, targets, state="OPEN", repository="Eagle-10/565-Marketplace-Eagle10"):
    return {"number": number, "state": state,
            "linked_issues": [{"number": target, "repository": repository} for target in targets]}


def connection(nodes, cursor=None):
    return {"nodes": nodes, "pageInfo": {"hasNextPage": cursor is not None,
                                         "endCursor": cursor}}


def graphql_pr(number, targets, cursor=None, state="OPEN"):
    return {"number": number, "state": state, "closingIssuesReferences": connection(
        [{"number": target, "repository": {"nameWithOwner": "Eagle-10/565-Marketplace-Eagle10"}}
         for target in targets], cursor)}


def test_demo_expected_results():
    data = metrics.read_json(FIXTURE)
    assert metrics.calculate_rcr(data)["percentage"] == 66.67
    rsi = metrics.calculate_rsi(data)
    assert (rsi["numerator"], rsi["denominator"], rsi["percentage"]) == (1, 2, 50)
    assert len(rsi["details"][1]["candidates"]) > 1
    assert rsi["confirmed_rsi"] is None
    assert rsi["unassessable_issues"] == [103]
    assert metrics.calculate_frtc(data)["percentage"] == 66.67


@pytest.mark.parametrize("body", [
    "**Stakeholder(s):** Customers\n**Requirements:**\n- Functional: Validate the seller.\n**Implementation:** Add validation.",
    "(WHO) Stakeholder(s): Developers\n(WHY) Requirements:\n- Nonfunctional: Comply with PEP 8.\n(WHAT) Implementation:\n- Run a linter.",
    "# Stakeholders\nDevelopers\n# Requirements\n## Functional\nValidate the seller.\n# Implementation\nAdd validation.",
    "Stakeholder(s): Developers\nRequirements: Validate the seller.\nImplementation: Add validation.",
])
def test_supported_template_formats(body):
    assert metrics.calculate_rcr(snapshot([issue(body=body)]))["percentage"] == 100


@pytest.mark.parametrize("placeholder", ["", "TBD", "TODO", "N/A", "none", "...", "?", "To be determined"])
def test_empty_or_placeholder_template_fields(placeholder):
    body = f"Stakeholder(s): Customers\nRequirements: {placeholder}\nImplementation: Add tests."
    result = metrics.calculate_rcr(snapshot([issue(body=body)]))
    assert result["numerator"] == 0
    assert "requirements" in result["details"][0]["missing_sections"]


@pytest.mark.parametrize("indent", ["  ", "    ", "     ", "\t"])
def test_nested_requirements_are_not_mistaken_for_indented_code(indent):
    body = ("## Stakeholder(s)\nCustomers\n## Requirements\n- Functional:\n"
            f"{indent}- The system should respond quickly.\n"
            "## Implementation\nAdd validation.")
    data = snapshot([issue(body=body)])
    assert metrics.calculate_rcr(data)["percentage"] == 100
    result = metrics.calculate_rsi(data)
    assert (result["numerator"], result["denominator"]) == (1, 1)
    assert {finding["line"] for finding in result["details"][0]["candidates"]} == {5}


def test_nested_ordered_lists_and_continuations_remain_requirements():
    body = ("## Requirements\n1. Functional:\n"
            "    1. The system shall collect metrics.\n"
            "       It should respond quickly.\n"
            "## Implementation\nUse Flask.")
    result = metrics.calculate_rsi(snapshot([issue(body=body)]))
    assert result["numerator"] == 1
    assert any(finding["line"] == 4 for finding in result["details"][0]["candidates"])


@pytest.mark.parametrize("body", [
    "## Requirements\nThe system shall validate IDs.\n\n    - It should respond quickly.",
    "## Requirements\n- Functional: The system shall validate IDs.\n\n      - It should respond quickly.",
    "## Requirements\n- Functional: The system shall validate IDs.\n\n    ```\n    - It should respond quickly.\n    ```",
])
def test_real_indented_and_fenced_code_remains_excluded(body):
    result = metrics.calculate_rsi(snapshot([issue(body=body)]))
    assert result["numerator"] == 0


@pytest.mark.parametrize("implementation", ["", "TBD", "TODO"])
def test_evidence_metadata_cannot_complete_missing_implementation(implementation):
    body = ("## Stakeholder(s)\nDevelopers\n## Requirements\nValidate IDs.\n"
            f"## Implementation\n{implementation}\n"
            "## Implementation Evidence\n- Required Types: PR\n"
            "- Implementation PR: Pending")
    result = metrics.calculate_rcr(snapshot([issue(body=body)]))
    assert result["numerator"] == 0
    assert result["details"][0]["missing_sections"] == ["implementation"]


def test_evidence_and_implementation_have_separate_parser_buckets():
    body = ("## Implementation\nAdd validation.\n"
            "## Implementation Evidence\n- Required Types: PR")
    sections = metrics.parse_sections(body)
    assert [entry["text"] for entry in sections["implementation"]] == ["Add validation."]
    assert [entry["text"] for entry in sections["implementation_evidence"]] == ["Required Types: PR"]


def test_scope_uses_all_labelled_issue_states_and_excludes_prs():
    data = snapshot([
        issue(1, state="open"), issue(2, state="closed", labels=[{"name": "requirement"}]),
        issue(3, labels=["other"]), issue(4, pull_request={"url": "unused"}),
    ])
    for calculator in (metrics.calculate_rcr, metrics.calculate_rsi, metrics.calculate_frtc):
        assert calculator(data)["denominator"] == 2


def test_custom_label():
    result = metrics.calculate_rcr(snapshot([issue(labels=["Story"])]), label="Story")
    assert result["denominator"] == 1


def test_cannot_reuse_label_filtered_inventory_for_another_scope():
    with pytest.raises(metrics.MetricError, match="different label"):
        metrics.calculate_rcr(snapshot(collection_label="Requirement"), label="Story")


@pytest.mark.parametrize("calculator", [metrics.calculate_rcr, metrics.calculate_rsi, metrics.calculate_frtc])
def test_zero_denominator_is_na(calculator):
    result = calculator(snapshot([]))
    assert result["percentage"] is None
    assert result["status"] == "not_applicable"


def test_empty_issues_are_not_clean_rsi():
    data = snapshot([issue(1, body=""), issue(2)])
    rsi = metrics.calculate_rsi(data)
    assert rsi["denominator"] == 1
    assert rsi["unassessable_issues"] == [1]
    assert metrics.calculate_rcr(data)["denominator"] == 2
    assert metrics.calculate_frtc(data)["denominator"] == 2


def test_alternative_document_has_requirements_but_not_invented_template_fields():
    body = ("## Purpose\nDocument sell behavior.\n## Functional Requirements\n"
            "### SELL-1: Create listing\nThe seller shall enter a title.\n"
            "## Assumptions / Open Questions\nShould we allow duplicates?\n"
            "## Planned Verification\nTests could use a fixture.")
    data = snapshot([issue(body=body)])
    assert metrics.calculate_rcr(data)["details"][0]["missing_sections"] == ["stakeholders", "implementation"]
    result = metrics.calculate_rsi(data)
    assert result["denominator"] == 1
    assert result["numerator"] == 0


@pytest.mark.parametrize("text, expected", [
    ("The page SHOULD respond quickly and display some items, etc.", True),
    ("The system shall collect metrics periodically.", True),
    ("The system shall respond in 50 ms for 95% of requests.", False),
    ("All existing unit tests shall pass.", False),
    ("The system shall reject every unknown seller ID.", False),
    ("The system shall validate the seller ID. It shall reject unknown IDs.", False),
    ("TODO", True),
])
def test_candidate_vs_context_rate(text, expected):
    result = metrics.calculate_rsi(snapshot([issue(body=with_requirement(text))]))
    assert bool(result["numerator"]) == expected


@pytest.mark.parametrize("kind, count", [("Functional", 1), ("Nonfunctional", 0), ("Non-functional", 0)])
def test_should_uses_team_nonfunctional_policy(kind, count):
    data = snapshot([issue(body=with_requirement("The system should comply with PEP 8.", kind))])
    result = metrics.calculate_rsi(data)
    assert result["numerator"] == count
    if not count:
        assert any(f["term"] == "should" for f in result["details"][0]["context_notes"])


def test_boundary_and_multiterm_matching():
    assert not metrics.find_rule_matches("wholesome somebody shoulder", ["some", "should"])
    assert metrics.find_rule_matches("if   possible", ["if possible"])[0][0] == "if   possible"
    assert len(metrics.find_rule_matches("etc.", ["etc", "etc."])) == 1


def test_count_per_issue_not_per_word():
    result = metrics.calculate_rsi(snapshot([
        issue(1, body=with_requirement("The page should quickly display some items, etc.")),
        issue(2),
    ]))
    assert result["numerator"] == 1
    assert result["denominator"] == 2
    assert len(result["details"][0]["candidates"]) >= 4


def test_ignore_code_quotes_urls_comments_implementation_and_baselines():
    body = ("Stakeholder(s): some customers\n## Requirements\n### Functional\n"
            "The system shall validate a seller ID.\n"
            "> This old description should use some data.\n"
            "```python\n# should quickly do something\n```\n"
            "~~~\nTODO\n~~~\n"
            "<!-- TODO some\nshould -->\n"
            "`should` [reference](https://example.test/should/some)\n"
            "Related Metric: some tests might fail\n"
            "## Implementation\nIt should use some data, etc.")
    result = metrics.calculate_rsi(snapshot([issue(body=body)]))
    assert result["numerator"] == 0


def test_rationale_etc_not_an_open_ended_behavior():
    text = "Source code shall comply with PEP 8 to enhance consistency, readability, maintainability, etc."
    result = metrics.calculate_rsi(snapshot([issue(body=with_requirement(text, "Nonfunctional"))]))
    assert result["numerator"] == 0


@pytest.mark.parametrize("extra_section", [
    "## Assumptions / Open Questions", "**Open Questions:**", "Rationale:",
    "### Related Work", "**Planned Verification:**", "Historical Description:",
])
def test_named_exclusions_also_end_bold_requirement_sections(extra_section):
    body = ("**Stakeholder(s):** Customers\n**Requirements:**\n"
            "- Functional: The system shall reject unknown IDs.\n"
            f"{extra_section}\nThis might need some clarification, etc.\n"
            "**Implementation:** Add tests.")
    result = metrics.calculate_rsi(snapshot([issue(body=body)]))
    assert result["numerator"] == 0


def test_http_request_is_read_only_and_uses_header_credentials():
    api = reader()
    response = Mock()
    response.__enter__ = Mock(return_value=response)
    response.__exit__ = Mock(return_value=False)
    response.read.return_value = b'[]'
    api.opener.open = Mock(return_value=response)
    assert api.request("https://github.iu.edu/api/v3/repos/x/y/issues") == []
    request = api.opener.open.call_args.args[0]
    assert request.method == "GET"
    assert request.data is None
    assert "fake-offline-token" not in request.full_url
    assert request.get_header("Authorization") == "Bearer fake-offline-token"
    api.request(api.graphql_url, {"query": "query { viewer { login } }", "variables": {}})
    request = api.opener.open.call_args.args[0]
    assert request.method == "POST"
    assert json.loads(request.data)["query"].startswith("query")


def test_real_line_numbers_survive_html_comments():
    body = "<!-- first\nsecond -->\n## Requirements\nThe page should respond quickly."
    result = metrics.calculate_rsi(snapshot([issue(body=body)]))
    assert {finding["line"] for finding in result["details"][0]["candidates"]} == {4}


@pytest.mark.parametrize("mutation", [
    {"schema_version": 99}, {"issues_complete": False}, {"issues": "not a list"},
    {"repository": "not-a-repository"}, {"issues": [issue(1), issue(1)]},
    {"issues": [issue(True)]}, {"issues": [issue(body=99)]},
    {"issues": [issue(labels=[{}])]},
])
def test_invalid_snapshot_not_a_zero_score(mutation):
    with pytest.raises(metrics.MetricError):
        metrics.calculate_rcr(snapshot(**mutation))


def test_word_list_version_and_validation(tmp_path):
    words = metrics.load_word_list()
    assert words["version"] == "1.0.0"
    assert len(words["rules"]) == 9
    words["rules"].append(deepcopy(words["rules"][0]))
    file = tmp_path / "words.json"
    metrics.write_json(file, words)
    with pytest.raises(metrics.MetricError):
        metrics.load_word_list(file)


def test_frtc_manual_links_merged_open_closed_cross_repo_and_duplicates():
    data = snapshot([issue(1), issue(2), issue(3), issue(4)], [
        linked_pr(11, [1, 1], "MERGED"), linked_pr(12, [2]),
        linked_pr(13, [3], "CLOSED"), linked_pr(14, [4], repository="other/repo"),
    ])
    result = metrics.calculate_frtc(data)
    assert (result["numerator"], result["denominator"]) == (2, 4)
    assert result["without_active_pr"] == [3, 4]
    assert len(result["details"][0]["linked_prs"]) == 1
    assert result["implementation_match_verified"] is False


def test_bare_mentions_never_create_links():
    data = snapshot([issue()], [{**linked_pr(11, []), "body": "Discusses #1; fixes #1"}])
    assert metrics.calculate_frtc(data)["numerator"] == 0


@pytest.mark.parametrize("pulls", [
    [linked_pr(1, []), linked_pr(1, [])],
    [{"number": 1, "state": "OPEN"}],
    [{"number": 1, "state": "other", "linked_issues": []}],
    [{"number": 1, "state": "OPEN", "linked_issues": [{"number": 1}]}],
])
def test_malformed_links_fail_explicitly(pulls):
    with pytest.raises(metrics.MetricError):
        metrics.calculate_frtc(snapshot(pulls=pulls))


def test_partial_links_are_unavailable_not_zero():
    result = metrics.calculate_frtc(snapshot(links_complete=False))
    assert result["status"] == "unavailable"
    assert result["percentage"] is None
    assert result["numerator"] is None
    assert result["denominator"] == 1


def reader():
    return metrics.GitHubReader("fake-offline-token", "https://github.iu.edu/api/v3")


def test_enterprise_and_public_endpoints():
    assert reader().graphql_url == "https://github.iu.edu/api/graphql"
    assert metrics.GitHubReader("fake", "https://api.github.com").graphql_url == "https://api.github.com/graphql"


@pytest.mark.parametrize("api, graphql, token", [
    ("http://github.iu.edu/api/v3", None, "fake"),
    ("https://user:pass@github.iu.edu/api/v3", None, "fake"),
    ("https://github.iu.edu/api/v3", "https://other.example/graphql", "fake"),
    ("https://github.iu.edu/api/v3", None, ""),
])
def test_credentials_and_hosts_guarded(api, graphql, token):
    with pytest.raises(metrics.MetricError):
        metrics.GitHubReader(token, api, graphql)


def test_redirects_are_not_followed():
    assert metrics.NoRedirect().redirect_request(None, None, 302, "", {}, "https://other.example") is None


def test_rest_pagination_and_pr_exclusion():
    api = reader()
    first = [issue(i) for i in range(1, 100)] + [issue(100, pull_request={})]
    api.request = Mock(side_effect=[first, [issue(101)]])
    result = api.issues("Eagle-10/565-Marketplace-Eagle10", "Requirement")
    assert len(result) == 100
    assert "page=2" in api.request.call_args_list[1].args[0]
    assert "state=all" in api.request.call_args_list[0].args[0]


def test_graphql_outer_and_nested_pagination():
    api = reader()
    api.graphql = Mock(side_effect=[
        {"pullRequests": connection([graphql_pr(11, [1], cursor="link-next")], "pr-next")},
        {"pullRequest": {"closingIssuesReferences": connection([
            {"number": 2, "repository": {"nameWithOwner": "Eagle-10/565-Marketplace-Eagle10"}}
        ])}},
        {"pullRequests": connection([graphql_pr(12, [3], state="MERGED")])},
    ])
    result = api.pull_requests("Eagle-10/565-Marketplace-Eagle10")
    assert len(result) == 2
    assert [target["number"] for target in result[0]["linked_issues"]] == [1, 2]
    assert api.graphql.call_args_list[1].args[1]["after"] == "link-next"
    assert api.graphql.call_args_list[2].args[1]["after"] == "pr-next"


def test_repeated_cursor_is_an_error():
    with pytest.raises(metrics.MetricError):
        metrics.GitHubReader.next_cursor(connection([], "same"), {"same"})


def test_graphql_errors_and_null_repository_are_not_empty_results():
    api = reader()
    api.request = Mock(return_value={"data": {"repository": {}}, "errors": [{"message": "secret data"}]})
    with pytest.raises(metrics.MetricError, match="partial errors"):
        api.graphql("query {}", {})
    api.request = Mock(return_value={"data": {"repository": None}})
    with pytest.raises(metrics.MetricError, match="unavailable"):
        api.graphql("query {}", {})


def test_http_error_does_not_expose_token_or_server_body():
    api = reader()
    api.opener.open = Mock(side_effect=HTTPError("https://github.iu.edu", 403, "fake-offline-token secret", {}, None))
    with pytest.raises(metrics.MetricError) as caught:
        api.request("https://github.iu.edu/api/v3/repos/x/y/issues")
    assert "403" in str(caught.value)
    assert "fake-offline-token" not in str(caught.value)


def test_collect_link_failure_preserves_other_metrics():
    api = Mock()
    api.issues.return_value = [issue()]
    api.pull_requests.side_effect = metrics.MetricError("Read permission unavailable.")
    result = metrics.collect_snapshot(api, "Eagle-10/565-Marketplace-Eagle10")
    assert metrics.calculate_rcr(result)["percentage"] == 100
    assert metrics.calculate_rsi(result)["denominator"] == 1
    assert metrics.calculate_frtc(result)["percentage"] is None
    assert result["warnings"]


def test_issue_collection_failure_is_not_swallowed():
    api = Mock()
    api.issues.side_effect = metrics.MetricError("No issue access.")
    with pytest.raises(metrics.MetricError):
        metrics.collect_snapshot(api, "Eagle-10/565-Marketplace-Eagle10")


@pytest.mark.parametrize("name, percentage", [("rcr", 66.67), ("rsi", 50), ("frtc", 66.67)])
def test_three_real_cli_entrypoints(name, percentage, tmp_path):
    target = tmp_path / f"{name}.json"
    process = subprocess.run(
        [sys.executable, str(ROOT / "helper-scripts" / f"calculate_{name}.py"),
         "--input", str(FIXTURE), "--output", str(target)],
        capture_output=True, text=True, check=False, cwd=tmp_path,
    )
    assert process.returncode == 0, process.stderr
    assert metrics.read_json(target)["percentage"] == percentage
    assert "advisory only" in process.stdout


def test_rsi_custom_word_list_cli(tmp_path):
    words = metrics.load_word_list()
    words["version"] = "test-version"
    words["rules"] = [rule for rule in words["rules"] if rule["level"] == "context"]
    config = tmp_path / "words.json"
    output = tmp_path / "rsi.json"
    metrics.write_json(config, words)
    assert metrics.metric_cli("rsi", ["--input", str(FIXTURE), "--word-list", str(config),
                                      "--output", str(output)]) == 0
    result = metrics.read_json(output)
    assert result["word_list_version"] == "test-version"
    assert result["numerator"] == 0


def test_cli_invalid_json_is_operational_error(tmp_path):
    broken = tmp_path / "broken.json"
    broken.write_text("not JSON", encoding="utf-8")
    assert metrics.metric_cli("rcr", ["--input", str(broken)]) == 2


def test_report_and_json_do_not_execute_or_render_untrusted_content(tmp_path):
    marker = tmp_path / "must-not-exist"
    text = f'The page should display <script>alert(1)</script> | data; $(touch {marker}).'
    data = snapshot([issue(body=with_requirement(text))])
    results = [metrics.calculate_rcr(data), metrics.calculate_rsi(data), metrics.calculate_frtc(data)]
    for name, result in zip(("rcr", "rsi", "frtc"), results):
        metrics.write_json(tmp_path / f"{name}.json", result)
    assert metrics.main(["report", "--directory", str(tmp_path)]) == 0
    rendered = (tmp_path / "summary.md").read_text(encoding="utf-8")
    assert "<script>" not in rendered
    assert "&#124;" in rendered
    assert not marker.exists()
    assert (tmp_path / "summary.json").is_file()


def test_report_refuses_mixed_snapshots(tmp_path):
    data = snapshot()
    results = [metrics.calculate_rcr(data), metrics.calculate_rsi(data), metrics.calculate_frtc(data)]
    results[1]["captured_at"] = "different"
    for name, result in zip(("rcr", "rsi", "frtc"), results):
        metrics.write_json(tmp_path / f"{name}.json", result)
    assert metrics.main(["report", "--directory", str(tmp_path)]) == 2


def test_report_refuses_mixed_scopes(tmp_path):
    data = snapshot()
    results = [metrics.calculate_rcr(data), metrics.calculate_rsi(data), metrics.calculate_frtc(data)]
    results[1]["scope"]["label"] = "Story"
    for name, result in zip(("rcr", "rsi", "frtc"), results):
        metrics.write_json(tmp_path / f"{name}.json", result)
    assert metrics.main(["report", "--directory", str(tmp_path)]) == 2


def test_preview_labels_synthetic_data_explicitly():
    data = metrics.read_json(FIXTURE)
    results = [metrics.calculate_rcr(data), metrics.calculate_rsi(data), metrics.calculate_frtc(data)]
    assert "Synthetic offline demo" in metrics.render_report(results)


def test_bom_input_is_supported(tmp_path):
    target = tmp_path / "bom.json"
    target.write_text(json.dumps(snapshot()), encoding="utf-8-sig")
    assert metrics.calculate_rcr(metrics.read_json(target))["percentage"] == 100


def test_no_mutation_of_snapshot():
    data = metrics.read_json(FIXTURE)
    before = deepcopy(data)
    metrics.calculate_rcr(data)
    metrics.calculate_rsi(data)
    metrics.calculate_frtc(data)
    assert data == before


def test_workflow_is_read_only_advisory_default_branch_only():
    workflow = (ROOT / ".github" / "workflows" / "requirements_metrics.yml").read_text(encoding="utf-8")
    assert "pull_request_target:" in workflow
    assert "types: [opened, edited, labeled, unlabeled" in workflow
    assert "synchronize" in workflow and "closed" in workflow
    assert "workflow_dispatch:" in workflow
    assert "17 13 * * 1" in workflow
    assert "contents: read" in workflow
    assert "issues: read" in workflow
    assert "pull-requests: read" in workflow
    assert ": write" not in workflow
    assert "continue-on-error: true" in workflow
    assert "ref: ${{ github.event.repository.default_branch }}" in workflow
    assert "persist-credentials: false" in workflow
    assert "head.sha" not in workflow and "head.ref" not in workflow
    assert "git push" not in workflow and "git commit" not in workflow
    assert "pip install" not in workflow
    assert "github.event.issue.body" not in workflow
    assert "github.event.pull_request.body" not in workflow
    assert "actions/upload-artifact@v3.2.2-node20" in workflow


def test_workflow_initializes_report_directory_in_a_step_not_job_env():
    workflow = (ROOT / ".github" / "workflows" / "requirements_metrics.yml").read_text(encoding="utf-8")
    assert "    env:\n      REPORT_DIRECTORY:" not in workflow
    assert "${{ runner.temp }}" not in workflow
    assert "- name: Initialize report directory" in workflow
    assert "REPORT_DIRECTORY=$RUNNER_TEMP/requirements-metrics-$GITHUB_RUN_ID-$GITHUB_RUN_ATTEMPT" in workflow
    assert '>> "$GITHUB_ENV"' in workflow
    assert workflow.index("- name: Initialize report directory") < workflow.index("- name: Collect one read-only snapshot")
