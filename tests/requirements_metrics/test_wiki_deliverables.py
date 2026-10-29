"""Offline tests for FRTC PR and Wiki deliverable associations.

Use Python 3.10+ in your virtual environment. From the repository root:
    python -m pip install -r requirements.txt  # First-time setup only.
    python -m pytest tests/requirements_metrics -q

The PR/Wiki sample is fixtures/wiki_deliverables_snapshot.json beside this file.
All inputs are local test data; no GitHub token or network access is needed.
Wiki checks validate recorded links without fetching pages or verifying content.
"""

from copy import deepcopy
import importlib.util
from pathlib import Path
from unittest.mock import Mock

import pytest


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "wiki_metrics_under_test", ROOT / "helper-scripts" / "requirements_metrics.py")
metrics = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(metrics)
WIKI = "https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/wiki/Requirements-Process"
FIXTURE = Path(__file__).parent / "fixtures" / "wiki_deliverables_snapshot.json"


def snapshot(body=None, pulls=None, **extra):
    return {"schema_version": 1, "repository": "Eagle-10/565-Marketplace-Eagle10",
            "server_url": "https://github.iu.edu", "captured_at": "2026-10-19T13:17:00Z",
            "issues_complete": True, "links_complete": True, "warnings": [],
            "issues": [{"number": 2, "labels": ["Requirement"], "body": body or ""}],
            "pull_requests": pulls or [], **extra}


def pull(state="OPEN"):
    return {"number": 10, "state": state, "linked_issues": [
        {"number": 2, "repository": "Eagle-10/565-Marketplace-Eagle10"}]}


def test_preview_retains_2_and_4_and_separates_channels():
    data = metrics.read_json(FIXTURE)
    result = metrics.calculate_frtc(data)
    assert result["metric"] == "FRTC_DELIVERABLE_LINK"
    assert (result["numerator"], result["denominator"], result["percentage"]) == (4, 5, 80)
    assert result["associations"]["pr"]["issue_ids"] == [101, 102]
    assert result["associations"]["wiki"]["issue_ids"] == [2, 4, 102]
    assert result["associations"]["both_issue_ids"] == [102]
    assert result["associations"]["pr"]["percentage"] == 40
    assert result["associations"]["wiki"]["percentage"] == 60
    assert result["without_deliverable"] == [103]
    assert len(result["details"][0]["linked_wiki_pages"]) == 2
    # #4 and #102 declare evidence only; that cannot replace Implementation.
    assert metrics.calculate_rcr(data)["percentage"] == 40
    assert metrics.calculate_rsi(data)["percentage"] == 20


@pytest.mark.parametrize("heading", [
    "## Implementation", "Implementation:", "**Implementation:**",
    "(WHAT) Implementation:", "## Implementation Evidence", "**Implementation Evidence:**",
])
def test_explicit_implementation_section_formats(heading):
    result = metrics.calculate_frtc(snapshot(f"{heading}\n- Deliverable: [Wiki]({WIKI})"))
    assert result["percentage"] == 100
    assert result["details"][0]["linked_wiki_pages"][0]["url"] == WIKI


@pytest.mark.parametrize("heading", ["## Implementation", "## Implementation Evidence"])
@pytest.mark.parametrize("indent", ["    ", "     ", "\t"])
def test_nested_wiki_deliverables_are_not_skipped(heading, indent):
    body = f"{heading}\n- Deliverables:\n{indent}- [Wiki]({WIKI})"
    result = metrics.calculate_frtc(snapshot(body))
    assert result["percentage"] == 100
    assert result["details"][0]["linked_wiki_pages"][0]["line"] == 3


def test_evidence_section_resets_implementation_reference_block():
    body = (f"## Implementation\nSource: {WIKI}\n"
            f"## Implementation Evidence\n[Wiki]({WIKI})")
    assert metrics.calculate_frtc(snapshot(body))["percentage"] == 100


def test_empty_evidence_section_does_not_erase_real_implementation_wiki_links():
    body = f"## Implementation\n{WIKI}\n## Implementation Evidence\nRequired Types: Wiki"
    result = metrics.calculate_frtc(snapshot(body))
    assert result["percentage"] == 100
    assert result["details"][0]["required_types"] == ["WIKI"]


@pytest.mark.parametrize("body", [
    f"## Requirements\nSource: [Wiki]({WIKI})",
    f"## Stakeholder(s)\n[Wiki]({WIKI})",
    f"Reference: {WIKI}",
    f"## Implementation\nSource: [Wiki]({WIKI})",
    f"## Implementation\n### References\n[Wiki]({WIKI})",
    f"## Implementation\n```\n[Wiki]({WIKI})\n```",
    f"## Implementation\n> Old implementation: [Wiki]({WIKI})",
    f"## Implementation\n<!-- [Wiki]({WIKI}) -->",
    f"## Implementation\n`{WIKI}`",
    f"## Implementation\n![Image]({WIKI})",
    f"## Implementation\n[{WIKI}](https://example.test/reference)",
    f"## Implementation\n## Open Questions\n[Wiki]({WIKI})",
])
def test_sources_quotes_code_and_images_are_not_wiki_deliverables(body):
    assert metrics.calculate_frtc(snapshot(body))["percentage"] == 0


def test_source_block_can_be_followed_by_explicit_deliverable():
    body = f"## Implementation\nSource: {WIKI}\nDeliverable: {WIKI}"
    result = metrics.calculate_frtc(snapshot(body))
    assert result["percentage"] == 100
    assert result["details"][0]["linked_wiki_pages"][0]["line"] == 3


@pytest.mark.parametrize("suffix", ["", "#Section", "/", "#another-section"])
def test_wiki_links_are_deduplicated_by_page(suffix):
    result = metrics.calculate_frtc(snapshot(
        f"## Implementation\n[First]({WIKI})\n[Again]({WIKI}{suffix})"))
    assert len(result["details"][0]["linked_wiki_pages"]) == 1


@pytest.mark.parametrize("target", [
    "https://example.test/Eagle-10/565-Marketplace-Eagle10/wiki/Requirements-Process",
    "https://github.iu.edu/Other/Repo/wiki/Requirements-Process",
    "http://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/wiki/Requirements-Process",
    "https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/wiki",
    "https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/wiki/_edit",
    "https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/wiki/Page/_edit",
    "https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/wiki/%2e%2e",
    "https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/wiki/Page%2f_edit",
    "https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/wiki/Page?edit=true",
    "https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/wiki/Page%0aInjected",
    "https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/wiki/Page%5cInjected",
    "https://evil@github.iu.edu/Eagle-10/565-Marketplace-Eagle10/wiki/Page",
    "https://github.iu.edu.evil.test/Eagle-10/565-Marketplace-Eagle10/wiki/Page",
    "javascript:alert(1)",
])
def test_only_concrete_same_repo_wiki_pages_are_accepted(target):
    result = metrics.calculate_frtc(snapshot(f"## Implementation\n[Deliverable]({target})"))
    assert result["percentage"] == 0


@pytest.mark.parametrize("target", [
    WIKI, f"<{WIKI}>", f"[Wiki]({WIKI} \"Page title\")",
    "[Wiki](/Eagle-10/565-Marketplace-Eagle10/wiki/Requirements-Process)",
])
def test_bare_autolink_inline_and_relative_links(target):
    result = metrics.calculate_frtc(snapshot(f"## Implementation\n{target}"))
    assert result["percentage"] == 100


def test_balanced_parentheses_in_page_url():
    target = "https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/wiki/Guide(1)"
    result = metrics.calculate_frtc(snapshot(f"## Implementation\n[Guide]({target})"))
    assert result["details"][0]["linked_wiki_pages"][0]["url"].endswith("Guide%281%29")


def test_public_github_host_is_explicit_not_inferred_from_untrusted_links():
    data = snapshot("## Implementation\n" + WIKI, server_url="https://github.com")
    assert metrics.calculate_frtc(data)["percentage"] == 0
    data["issues"][0]["body"] = "## Implementation\n" + WIKI.replace("github.iu.edu", "github.com")
    assert metrics.calculate_frtc(data)["percentage"] == 100


@pytest.mark.parametrize("types, has_pr, has_wiki, covered", [
    ("PR, Wiki", True, True, True),
    ("PR, Wiki", True, False, False),
    ("PR, Wiki", False, True, False),
    ("Wiki", False, True, True),
    ("PR", True, False, True),
    ("pr, wiki", True, True, True),
])
def test_required_type_checklist_requires_every_declared_type(types, has_pr, has_wiki, covered):
    body = f"## Implementation Evidence\n- Required Types: {types}\n"
    if has_wiki:
        body += f"- Wiki Deliverable: [Wiki]({WIKI})"
    result = metrics.calculate_frtc(snapshot(body, [pull()] if has_pr else []))
    assert result["details"][0]["covered"] is covered
    assert result["numerator"] == int(covered)


@pytest.mark.parametrize("declaration", ["", "Video", "PR,", "PR and Wiki"])
def test_invalid_required_types_are_advisory_uncovered_not_silently_accepted(declaration):
    result = metrics.calculate_frtc(snapshot(
        f"## Implementation Evidence\nRequired Types: {declaration}\nDeliverable: {WIKI}", [pull()]))
    assert result["numerator"] == 0
    assert result["details"][0]["declaration_errors"]
    assert result["warnings"]


def test_pr_and_wiki_do_not_double_count_one_issue():
    result = metrics.calculate_frtc(snapshot(f"## Implementation\n{WIKI}", [pull()]))
    assert result["numerator"] == result["denominator"] == 1
    assert result["associations"]["pr"]["numerator"] == 1
    assert result["associations"]["wiki"]["numerator"] == 1


def test_wiki_only_requirements_stay_in_denominator_without_prs():
    data = metrics.read_json(FIXTURE)
    data["issues"] = data["issues"][:2]
    data["pull_requests"] = []
    result = metrics.calculate_frtc(data)
    assert (result["numerator"], result["denominator"]) == (2, 2)
    assert result["associations"]["pr"]["percentage"] == 0
    assert result["associations"]["wiki"]["percentage"] == 100


def test_pr_api_failure_does_not_discard_known_wiki_evidence():
    data = metrics.read_json(FIXTURE)
    data["links_complete"] = False
    data["pull_requests"] = []
    result = metrics.calculate_frtc(data)
    assert result["percentage"] is None
    assert result["status"] == "partial"
    assert result["confirmed_covered_count"] == 2  # #102 requires PR as well.
    assert result["associations"]["pr"]["status"] == "unavailable"
    assert result["associations"]["wiki"]["percentage"] == 60
    assert set(result["unknown_coverage_issues"]) == {101, 102, 103}


def test_wiki_sufficient_without_pr_inventory_for_wiki_only_requirement():
    result = metrics.calculate_frtc(snapshot(f"## Implementation\n{WIKI}", links_complete=False))
    assert result["percentage"] == 100
    assert result["associations"]["pr"]["percentage"] is None
    assert result["warnings"]


def test_declared_missing_wiki_is_uncovered_even_when_pr_unknown():
    body = "## Implementation Evidence\nRequired Types: PR, Wiki\nDeliverable: PR pending"
    result = metrics.calculate_frtc(snapshot(body, links_complete=False))
    assert result["percentage"] == 0
    assert result["details"][0]["covered"] is False


def test_page_existence_and_semantics_are_not_claimed_or_network_fetched(monkeypatch):
    network = Mock(side_effect=AssertionError("No Wiki HTTP request is allowed"))
    monkeypatch.setattr(metrics.GitHubReader, "request", network)
    result = metrics.calculate_frtc(snapshot(f"## Implementation\n{WIKI}"))
    assert result["implementation_match_verified"] is False
    assert result["wiki_reachability_verified"] is False
    assert result["details"][0]["linked_wiki_pages"][0]["reachability_verified"] is False
    network.assert_not_called()


def test_report_separates_both_link_types_and_lists_coverage_decisions():
    data = metrics.read_json(FIXTURE)
    results = [metrics.calculate_rcr(data), metrics.calculate_rsi(data), metrics.calculate_frtc(data)]
    text = metrics.render_report(results)
    assert "### PR associations" in text
    assert "### Wiki deliverable associations" in text
    assert "### Coverage decisions" in text
    assert "Issue #2:" in text and "Issue #4:" in text
    assert "4/5 = 80.00%" in text
    assert "2/5 = 40.00%" in text
    assert "3/5 = 60.00%" in text
    assert "page existence" in text
    assert "not a current github measurement" in text.casefold()


def test_new_report_preserves_snapshot_input_and_declares_new_definition():
    data = metrics.read_json(FIXTURE)
    before = deepcopy(data)
    result = metrics.calculate_frtc(data)
    assert data == before
    assert result["definition_version"] == "requirements-v2.1.1"
    assert result["advisory_only"] is True


def test_new_fixture_real_cli_and_report_generation(tmp_path):
    for name in ("rcr", "rsi", "frtc"):
        assert metrics.metric_cli(name, ["--input", str(FIXTURE), "--output", str(tmp_path / f"{name}.json")]) == 0
    assert metrics.main(["report", "--directory", str(tmp_path)]) == 0
    assert metrics.read_json(tmp_path / "frtc.json")["percentage"] == 80
    assert "Wiki deliverable associations" in (tmp_path / "summary.md").read_text(encoding="utf-8")


def test_workflow_refreshes_on_wiki_events_without_write_permissions():
    text = (ROOT / ".github" / "workflows" / "requirements_metrics.yml").read_text(encoding="utf-8")
    assert "  gollum:" in text
    assert ": write" not in text
    assert "Check recorded PR and Wiki deliverable coverage" in text
