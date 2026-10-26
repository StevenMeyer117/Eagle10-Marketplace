"""Shared, standard-library-only requirements metrics and read-only GitHub collection.

Definitions v2 are operational proxies: template content completeness, candidate
smell incidence and recorded PR/Wiki deliverable links, not semantic verification.
"""

import argparse
from datetime import datetime, timezone
import html
import json
import os
from pathlib import Path
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlencode, urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener


ROOT = Path(__file__).resolve().parent.parent
DEFAULT_WORD_LIST = ROOT / "config" / "requirements_rsi_words.json"
DEFINITION_VERSION = "requirements-v2.1.1"
SCHEMA_VERSION = 1
SECTION_NAMES = ("stakeholders", "requirements", "implementation")
PLACEHOLDER = re.compile(
    r"^(?:n/?a|none|tbd|tbc|todo|to be (?:determined|decided|specified)|"
    r"not (?:applicable|specified)|-+|\?+|\.{2,})[.!]?$", re.I,
)
LABEL_LINE = re.compile(
    r"^(?:\((?:who|why|what)\)\s*)?"
    r"(stakeholders?(?:\(s\))?|requirements?|implementation(?: evidence)?|"
    r"functional(?: requirements?)?|non[- ]?functional(?: requirements?)?|"
    r"related metrics?(?:\s*\(if applicable\))?)\s*(?::\s*(.*))?$", re.I,
)
EXCLUDED_SECTION = re.compile(
    r"^(?:purpose|rationale|assumptions(?:\s*[/&]\s*open questions)?|"
    r"open questions|planned verification|related work|historical description|"
    r"old description)\s*(?::.*)?$", re.I,
)


class MetricError(ValueError):
    """Invalid input or incomplete collection; never represent this as zero."""


def utc_now():
    """Return an explicit UTC timestamp, independent of runner timezone."""
    return datetime.now(timezone.utc).isoformat()


def read_json(path):
    """Accept Windows UTF-8 BOM files as well as normal UTF-8 JSON."""
    with Path(path).open(encoding="utf-8-sig") as handle:
        return json.load(handle)


def write_json(path, value):
    """Write generated output, creating only the explicitly requested directory."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n",
                      encoding="utf-8")


def clean_markdown(body, preserve_links=False):
    """Keep original line numbers; exclude code, quotes, comments and URL targets."""
    body = re.sub(r"<!--.*?-->", lambda m: "\n" * m[0].count("\n"),
                  body or "", flags=re.S)
    fence = None
    list_content_indents = []
    for number, raw in enumerate(body.splitlines(), 1):
        expanded = raw.expandtabs(4)
        stripped = expanded.strip()
        marker = re.match(r"^(`{3,}|~{3,})", stripped)
        if fence:
            if (marker and marker[1][0] == fence[0]
                    and len(marker[1]) >= fence[1]
                    and not stripped[len(marker[1]):].strip()):
                fence = None
            continue
        if not stripped or stripped.startswith(">"):
            continue
        indent = len(expanded) - len(expanded.lstrip(" "))
        while list_content_indents and indent < list_content_indents[-1]:
            list_content_indents.pop()
        content_indent = list_content_indents[-1] if list_content_indents else 0
        # Indented code is relative to its enclosing list item's content, not
        # the document margin. Four/five-space nested bullets are normal prose.
        if indent - content_indent >= 4:
            continue
        if marker:
            fence = (marker[1][0], len(marker[1]))
            continue
        list_marker = re.match(r"^ *(?:[-*+]|\d+[.)]) +", expanded)
        if list_marker:
            list_content_indents.append(list_marker.end())
        text = re.sub(r"`+[^`]*`+", " ", stripped)
        if preserve_links:
            text = re.sub(r"<(https?://[^>\s]+)>", r"\1", text)
        else:
            text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
            text = re.sub(r"https?://\S+", " ", text)
        text = re.sub(r"<[^>]*>", " ", text)
        text = re.sub(r"\*\*|__", "", text)
        yield number, text.strip()


def parse_sections(body, preserve_links=False):
    """Parse team headings, bold labels and list labels without keyword guessing.

    Alternative documents (e.g. issue #33) can supply Requirements text but do
    not magically acquire missing Stakeholder(s) / Implementation fields.
    """
    sections = {name: [] for name in (*SECTION_NAMES, "implementation_evidence")}
    current, kind, root_level = None, "unspecified", None
    for line_number, text in clean_markdown(body, preserve_links=preserve_links):
        heading = re.match(r"^(#{1,6})\s+(.+?)(?:\s+#+)?$", text)
        level = len(heading[1]) if heading else None
        text = heading[2] if heading else text
        text = re.sub(r"^(?:[-*+]\s+|\d+[.)]\s+)", "", text).strip()
        if EXCLUDED_SECTION.fullmatch(text):
            current, kind, root_level = None, "unspecified", None
            continue
        match = LABEL_LINE.fullmatch(text)
        if match:
            label, content = match[1].lower(), (match[2] or "").strip()
            if label.startswith("stakeholder"):
                current, kind, root_level = "stakeholders", "unspecified", level
            elif label == "implementation evidence":
                current, kind, root_level = "implementation_evidence", "unspecified", level
            elif label == "implementation":
                current, kind, root_level = "implementation", "unspecified", level
            elif label.startswith("related metric"):
                current, kind = None, "related_metric"
            elif label.startswith(("functional", "nonfunctional", "non-functional",
                                   "non functional")):
                if current != "requirements":
                    root_level = level
                current = "requirements"
                kind = "nonfunctional" if label.startswith("non") else "functional"
            else:
                current, kind, root_level = "requirements", "unspecified", level
            if current and content:
                sections[current].append({"line": line_number, "text": content,
                                          "kind": kind})
            continue
        if heading and root_level is not None and level <= root_level:
            current, kind, root_level = None, "unspecified", None
        if current and text:
            sections[current].append({"line": line_number, "text": text,
                                      "kind": kind})
    return sections


def substantive(entries):
    """An empty field or placeholder alone is not meaningful field content."""
    return any(not PLACEHOLDER.fullmatch(entry["text"].strip()) for entry in entries)


def validate_snapshot(snapshot):
    """Fail explicitly for malformed/partial issue inventories, not at 0%."""
    if not isinstance(snapshot, dict) or snapshot.get("schema_version") != SCHEMA_VERSION:
        raise MetricError("Unsupported snapshot schema_version.")
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", snapshot.get("repository", "")):
        raise MetricError("Snapshot repository must be owner/name.")
    if snapshot.get("issues_complete") is not True:
        raise MetricError("Issue inventory is incomplete; metrics are unavailable.")
    if not isinstance(snapshot.get("issues"), list):
        raise MetricError("Snapshot issues must be a list.")
    seen = set()
    for issue in snapshot["issues"]:
        number = issue.get("number") if isinstance(issue, dict) else None
        if type(number) is not int or number < 1 or number in seen:
            raise MetricError("Issue numbers must be unique positive integers.")
        seen.add(number)
        if issue.get("body") is not None and not isinstance(issue.get("body"), str):
            raise MetricError(f"Issue #{number}: body must be text or null.")
        labels = issue.get("labels")
        if not isinstance(labels, list) or not all(
                isinstance(label, str) or
                (isinstance(label, dict) and isinstance(label.get("name"), str))
                for label in labels):
            raise MetricError(f"Issue #{number}: labels must be a list of names.")
    return snapshot


def scoped_issues(snapshot, label="Requirement"):
    """Use all labelled issues, open and closed; REST issues can also contain PRs."""
    validate_snapshot(snapshot)
    collected_label = snapshot.get("collection_label")
    if collected_label and collected_label.casefold() != label.casefold():
        raise MetricError("Snapshot was collected for a different label; recollect before changing scope.")
    return sorted((issue for issue in snapshot["issues"]
                   if "pull_request" not in issue and any(
                       (value if isinstance(value, str) else value["name"]).strip().casefold()
                       == label.casefold() for value in issue["labels"])),
                  key=lambda issue: issue["number"])


def result_base(metric, snapshot, label, numerator, denominator, details):
    """All rates are percentages; zero denominators are N/A, not perfect scores."""
    return {
        "metric": metric, "definition_version": DEFINITION_VERSION,
        "repository": snapshot["repository"], "captured_at": snapshot.get("captured_at"),
        "source": snapshot.get("source", "Unspecified snapshot source"),
        "scope": {"label": label, "states": ["open", "closed"], "unit": "issue"},
        "advisory_only": True, "status": "ok" if denominator else "not_applicable",
        "numerator": numerator, "denominator": denominator,
        "percentage": round(100 * numerator / denominator, 2) if denominator else None,
        "warnings": list(snapshot.get("warnings", [])), "details": details,
    }


def calculate_rcr(snapshot, label="Requirement"):
    """v2 template content completeness, not the original six semantic checks."""
    details = []
    for issue in scoped_issues(snapshot, label):
        sections = parse_sections(issue.get("body"))
        missing = [name for name in SECTION_NAMES if not substantive(sections[name])]
        details.append({"issue": issue["number"], "complete": not missing,
                        "missing_sections": missing})
    result = result_base("RCR_TEMPLATE", snapshot, label,
                         sum(item["complete"] for item in details), len(details), details)
    result["definition"] = "Issues with populated Stakeholder(s), Requirements and Implementation / all scoped issues."
    return result


def load_word_list(path=DEFAULT_WORD_LIST):
    """Validate the versioned vocabulary before classifying any text."""
    words = read_json(path)
    if not isinstance(words, dict) or not isinstance(words.get("version"), str):
        raise MetricError("Word list must declare a version.")
    if not isinstance(words.get("rules"), list) or not words["rules"]:
        raise MetricError("Word list rules must be a nonempty list.")
    seen = set()
    for rule in words["rules"]:
        if (not isinstance(rule, dict) or not isinstance(rule.get("id"), str)
                or rule["id"] in seen or rule.get("level") not in {"candidate", "context"}
                or not isinstance(rule.get("terms"), list) or not rule["terms"]
                or not all(isinstance(term, str) and term.strip() for term in rule["terms"])
                or not isinstance(rule.get("reason"), str)
                or not isinstance(rule.get("suggestion"), str)):
            raise MetricError("Invalid or duplicate word-list rule.")
        seen.add(rule["id"])
    return words


def find_rule_matches(text, terms):
    """Longest phrase wins at a position; match words, not substrings."""
    alternatives = [r"\s+".join(re.escape(part) for part in term.split())
                    for term in sorted(set(terms), key=len, reverse=True)]
    pattern = re.compile(r"(?<!\w)(?:" + "|".join(alternatives) + r")(?!\w)", re.I)
    return list(pattern.finditer(text))


def calculate_rsi(snapshot, label="Requirement", word_list=None):
    """Flag issue-level candidates; contextual hints never inflate the rate."""
    words = word_list if word_list is not None else load_word_list()
    details, denominator = [], 0
    for issue in scoped_issues(snapshot, label):
        entries = parse_sections(issue.get("body"))["requirements"]
        candidates, context = [], []
        for entry in entries:
            # Explanatory rationale isn't an extra mandatory behavior (#47).
            text = re.split(r"\s+(?:to enhance|for ease of)\b", entry["text"],
                            maxsplit=1, flags=re.I)[0]
            for rule in words["rules"]:
                for match in find_rule_matches(text, rule["terms"]):
                    level = rule["level"]
                    if (rule["id"] == "weak_modal" and match[0].casefold() == "should"
                            and entry["kind"] == "nonfunctional"):
                        level = "context"
                    finding = {"rule": rule["id"], "level": level,
                               "term": match[0], "line": entry["line"],
                               "excerpt": entry["text"], "reason": rule["reason"],
                               "suggestion": rule["suggestion"]}
                    (candidates if level == "candidate" else context).append(finding)
        assessable = bool(entries)
        denominator += assessable
        details.append({"issue": issue["number"], "assessable": assessable,
                        "assessment": ("candidate_smell" if candidates else "no_rule_match")
                        if assessable else "missing_requirements_text",
                        "candidates": candidates, "context_notes": context})
    result = result_base("RSI_CANDIDATE", snapshot, label,
                         sum(bool(item["candidates"]) for item in details), denominator, details)
    result.update({
        "definition": "Assessable issues with at least one candidate rule match / issues with explicit Requirements text. Human confirmation is separate.",
        "word_list_version": words["version"], "confirmed_rsi": None,
        "unassessable_issues": [item["issue"] for item in details if not item["assessable"]],
        "human_review_required": True,
    })
    return result


def recorded_pr_links(snapshot, issues):
    """Return known PR associations, or None if the inventory is incomplete."""
    if snapshot.get("links_complete") is not True:
        return None
    if not isinstance(snapshot.get("pull_requests"), list):
        raise MetricError("Complete PR links require a pull_requests list.")
    links = {issue["number"]: [] for issue in issues}
    seen = set()
    for pull in snapshot["pull_requests"]:
        number, state = pull.get("number"), pull.get("state")
        if type(number) is not int or number < 1 or number in seen:
            raise MetricError("PR numbers must be unique positive integers.")
        seen.add(number)
        if state not in {"OPEN", "MERGED", "CLOSED"}:
            raise MetricError(f"PR #{number}: invalid state.")
        if not isinstance(pull.get("linked_issues"), list):
            raise MetricError(f"PR #{number}: missing linked_issues.")
        for target in pull["linked_issues"]:
            if (not isinstance(target, dict) or type(target.get("number")) is not int
                    or not isinstance(target.get("repository"), str)):
                raise MetricError(f"PR #{number}: malformed linked issue.")
            if (target["repository"].casefold() == snapshot["repository"].casefold()
                    and target["number"] in links):
                record = {"pr": number, "state": state}
                if record not in links[target["number"]]:
                    links[target["number"]].append(record)
    return links


def evidence_urls(text):
    """Extract Markdown destinations and bare URLs, not URLs in link captions.

    Inline links support balanced parentheses and optional quoted titles.
    Reference-style links must be converted to inline links to count as evidence.
    """
    remaining = list(text)
    for match in re.finditer(r"!?\[[^\]\n]*\]\(", text):
        if all(char == " " for char in remaining[match.start():match.end()]):
            continue
        depth, end = 1, match.end()
        while end < len(text) and depth:
            if text[end] == "(":
                depth += 1
            elif text[end] == ")":
                depth -= 1
            end += 1
        if depth:
            continue
        target = text[match.end():end - 1].strip().split(maxsplit=1)
        if target and not match[0].startswith("!"):
            yield target[0].strip("<>")
        remaining[match.start():end] = " " * (end - match.start())
    for match in re.finditer(r"https?://[^\s<>\"']+", "".join(remaining)):
        target = match[0].rstrip(".,;:!?")
        while target.endswith(")") and target.count(")") > target.count("("):
            target = target[:-1]
        yield target


def wiki_page_url(target, snapshot):
    """Accept only concrete HTTPS Wiki pages on this repository's server.

    This validates link format/scope only, never page existence or semantics.
    The legacy server default keeps schema-1 IU snapshots usable offline.
    """
    server = urlparse(snapshot.get("server_url", "https://github.iu.edu"))
    if (server.scheme != "https" or not server.netloc or server.username
            or server.password or server.query or server.fragment
            or server.path not in {"", "/"}):
        raise MetricError("Snapshot server_url must be an HTTPS server origin.")
    if target.startswith("/") and not target.startswith("//"):
        target = f"https://{server.netloc}{target}"
    try:
        parsed = urlparse(target)
        if (parsed.scheme != "https" or parsed.netloc.casefold() != server.netloc.casefold()
                or parsed.username or parsed.password or parsed.query):
            return None
        path = unquote(parsed.path, errors="strict").rstrip("/")
    except (UnicodeError, ValueError):
        return None
    parts = path.split("/")
    if (len(parts) != 5 or "/".join(parts[1:3]).casefold()
            != snapshot["repository"].casefold() or parts[3] != "wiki"):
        return None
    page = parts[4]
    if (not page or page in {".", "..", "_new", "_edit", "_history", "_pages"}
            or any(ord(char) < 32 or char in "\\?#" for char in page)):
        return None
    canonical = f"https://{server.netloc.lower()}/" + quote("/".join(parts[1:]), safe="/-._~")
    return canonical


def wiki_evidence(issue, snapshot):
    """Only Implementation / Implementation Evidence links are deliverables.

    Source/Basis/References subheadings are excluded even inside that section.
    An optional Required Types declaration defines a mixed-deliverable checklist.
    """
    sections = parse_sections(issue.get("body"), preserve_links=True)
    entries = sorted(
        ((section, entry) for section in ("implementation", "implementation_evidence")
         for entry in sections[section]),
        key=lambda item: item[1]["line"],
    )
    links, required, errors, seen = [], set(), [], set()
    references = False
    previous_section = None
    for section, entry in entries:
        if section != previous_section:
            references = False
            previous_section = section
        text = entry["text"]
        if re.match(r"^(?:source(?:/basis)?|basis|references?|requirements? source)\s*(?::|$)",
                    text, re.I):
            references = True
            continue
        if re.match(r"^(?:deliverables?|wiki deliverables?|type|required types)\s*(?::|$)", text, re.I):
            references = False
        declaration = re.fullmatch(r"Required Types\s*:\s*(.*)", text, re.I)
        if declaration:
            types = {part.strip().upper() for part in declaration[1].split(",")}
            if not types or not types <= {"PR", "WIKI"}:
                errors.append("Required Types must be a comma-separated list of PR and/or Wiki.")
            else:
                required.update(types)
            continue
        if references:
            continue
        for target in evidence_urls(text):
            canonical = wiki_page_url(target, snapshot)
            if canonical and canonical not in seen:
                seen.add(canonical)
                links.append({"url": canonical, "line": entry["line"],
                              "excerpt": text, "reachability_verified": False})
    return links, sorted(required), errors


def deliverable_coverage(pr_present, wiki_present, required, errors):
    """Three-valued coverage: a missing PR inventory is unknown, never absent."""
    if errors:
        return False
    observations = {"PR": pr_present, "WIKI": wiki_present}
    if required:
        values = [observations[kind] for kind in required]
        if False in values:
            return False
        return None if None in values else True
    if True in observations.values():
        return True
    return None if pr_present is None else False


def association_summary(issue_ids, count, available=True):
    """Each channel uses all scoped issues, not a cherry-picked denominator."""
    return {"status": ("ok" if count else "not_applicable") if available else "unavailable",
            "numerator": len(issue_ids) if available else None, "denominator": count,
            "percentage": round(100 * len(issue_ids) / count, 2) if available and count else None,
            "issue_ids": issue_ids if available else None}


def calculate_frtc(snapshot, label="Requirement"):
    """v2.1 recorded PR OR explicit Wiki deliverable coverage, without exclusions."""
    issues = scoped_issues(snapshot, label)
    pr_links = recorded_pr_links(snapshot, issues)
    details = []
    for issue in issues:
        linked_prs = pr_links[issue["number"]] if pr_links is not None else []
        pr_present = (any(pr["state"] in {"OPEN", "MERGED"} for pr in linked_prs)
                      if pr_links is not None else None)
        wikis, required, errors = wiki_evidence(issue, snapshot)
        covered = deliverable_coverage(pr_present, bool(wikis), required, errors)
        details.append({"issue": issue["number"], "linked_prs": linked_prs,
                        "linked_wiki_pages": wikis, "pr_associated": pr_present,
                        "wiki_associated": bool(wikis), "required_types": required,
                        "coverage_policy": "all_required_types" if required else "any_supported_type",
                        "declaration_errors": errors, "covered": covered,
                        "coverage_status": ("unknown" if covered is None else
                                            "covered" if covered else "uncovered")})
    known_covered = sum(item["covered"] is True for item in details)
    unknown = [item["issue"] for item in details if item["covered"] is None]
    result = result_base("FRTC_DELIVERABLE_LINK", snapshot, label,
                         known_covered, len(issues), details)
    if unknown:
        result.update(status="partial" if known_covered else "unavailable",
                      numerator=None, percentage=None)
    if pr_links is None and issues:
        result["warnings"].append("PR links are unavailable. Wiki evidence is reported separately; unresolved total coverage is N/A, not zero.")
    if any(item["declaration_errors"] for item in details):
        result["warnings"].append("Invalid Required Types declaration(s) were not counted as covered; inspect per-issue evidence.")
    pr_ids = [item["issue"] for item in details if item["pr_associated"] is True]
    wiki_ids = [item["issue"] for item in details if item["wiki_associated"]]
    result.update({
        "definition": "Issues with a recorded open/merged PR or explicit same-repository Wiki deliverable / all scoped issues. Declared Required Types must all be linked. No semantic or page-existence verification.",
        "implementation_match_verified": False,
        "wiki_reachability_verified": False,
        "associations": {
            "pr": association_summary(pr_ids, len(issues), pr_links is not None),
            "wiki": association_summary(wiki_ids, len(issues)),
            "both_issue_ids": sorted(set(pr_ids) & set(wiki_ids)) if pr_links is not None else None,
        },
        "confirmed_covered_count": known_covered,
        "unknown_coverage_issues": unknown,
        "without_deliverable": [item["issue"] for item in details if item["covered"] is False],
        "without_active_pr": [item["issue"] for item in details if item["pr_associated"] is False],
    })
    return result


class NoRedirect(HTTPRedirectHandler):
    """Do not forward an authorization header to a redirect target."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class GitHubReader:
    """Only GET REST and read-only GraphQL queries. No mutations or shell calls."""

    def __init__(self, token, api_url, graphql_url=None):
        self.api_url = api_url.rstrip("/")
        parsed = urlparse(self.api_url)
        if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password:
            raise MetricError("GitHub API URL must be HTTPS without embedded credentials.")
        default_graphql = ("https://api.github.com/graphql" if parsed.netloc == "api.github.com"
                           else f"https://{parsed.netloc}/api/graphql")
        self.graphql_url = graphql_url or default_graphql
        self.server_url = ("https://github.com" if parsed.netloc == "api.github.com"
                           else f"https://{parsed.netloc}")
        graphql = urlparse(self.graphql_url)
        if (graphql.scheme != "https" or graphql.netloc != parsed.netloc
                or graphql.username or graphql.password):
            raise MetricError("GraphQL URL must use the same HTTPS API host.")
        if not token:
            raise MetricError("Set GH_TOKEN or GITHUB_TOKEN; never pass tokens on the command line.")
        self.token = token
        self.opener = build_opener(NoRedirect())

    def request(self, url, payload=None):
        """Never log token, response bodies or issue text on an API failure."""
        request = Request(
            url, data=json.dumps(payload).encode() if payload is not None else None,
            headers={"Authorization": f"Bearer {self.token}",
                     "Accept": "application/vnd.github+json", "Content-Type": "application/json",
                     "User-Agent": "Eagle10-Requirements-Metrics"},
            method="POST" if payload is not None else "GET",
        )
        try:
            with self.opener.open(request, timeout=45) as response:
                return json.load(response)
        except HTTPError as error:
            raise MetricError(f"GitHub API returned HTTP {error.code}; check read permissions and API settings.") from None
        except (URLError, TimeoutError, json.JSONDecodeError) as error:
            raise MetricError(f"GitHub API request failed ({type(error).__name__}); no metric was inferred.") from None

    def graphql(self, query, variables):
        data = self.request(self.graphql_url, {"query": query, "variables": variables})
        if not isinstance(data, dict) or data.get("errors") or not data.get("data"):
            raise MetricError("GraphQL collection failed or returned partial errors.")
        repository = data["data"].get("repository")
        if not isinstance(repository, dict):
            raise MetricError("Repository unavailable through GraphQL.")
        return repository

    def issues(self, repository, label):
        """Paginate without search API's 1,000-result ceiling."""
        items, page = [], 1
        while True:
            query = urlencode({"state": "all", "labels": label, "per_page": 100,
                               "page": page, "sort": "created", "direction": "asc"})
            batch = self.request(f"{self.api_url}/repos/{repository}/issues?{query}")
            if not isinstance(batch, list):
                raise MetricError("GitHub issues response was not a list.")
            items.extend(item for item in batch if "pull_request" not in item)
            if len(batch) < 100:
                return items
            page += 1

    def pull_requests(self, repository):
        """Use server-maintained closing links, including manual associations."""
        owner, name = repository.split("/")
        fields = """nodes { number state closingIssuesReferences(first:100) {
            nodes { number repository { nameWithOwner } }
            pageInfo { hasNextPage endCursor }
        }} pageInfo { hasNextPage endCursor }"""
        query = """query($owner:String!, $name:String!, $after:String) {
          repository(owner:$owner, name:$name) {
            pullRequests(first:50, after:$after, orderBy:{field:CREATED_AT,direction:ASC}) {
        """ + fields + "}}}"
        variables = {"owner": owner, "name": name, "after": None}
        records, seen_cursors = [], set()
        while True:
            connection = self.graphql(query, variables).get("pullRequests")
            if not isinstance(connection, dict) or not isinstance(connection.get("nodes"), list):
                raise MetricError("Missing pull request connection.")
            for node in connection["nodes"]:
                references = node.get("closingIssuesReferences")
                targets = self.linked_issues(references)
                cursor = self.next_cursor(references, set())
                nested_seen = set()
                while cursor is not None:
                    nested_query = """query($owner:String!, $name:String!, $number:Int!, $after:String) {
                      repository(owner:$owner, name:$name) { pullRequest(number:$number) {
                        closingIssuesReferences(first:100,after:$after) {
                          nodes { number repository { nameWithOwner } }
                          pageInfo { hasNextPage endCursor }
                        }
                      }}
                    }"""
                    nested_variables = {"owner": owner, "name": name,
                                        "number": node["number"], "after": cursor}
                    pull = self.graphql(nested_query, nested_variables).get("pullRequest")
                    if not isinstance(pull, dict):
                        raise MetricError("Missing pull request link connection.")
                    references = pull.get("closingIssuesReferences")
                    targets.extend(self.linked_issues(references))
                    nested_seen.add(cursor)
                    cursor = self.next_cursor(references, nested_seen)
                records.append({"number": node["number"], "state": node["state"],
                                "linked_issues": targets})
            cursor = self.next_cursor(connection, seen_cursors)
            if cursor is None:
                return records
            seen_cursors.add(cursor)
            variables["after"] = cursor

    @staticmethod
    def linked_issues(connection):
        if not isinstance(connection, dict) or not isinstance(connection.get("nodes"), list):
            raise MetricError("Missing explicit PR-link data.")
        return [{"number": item["number"], "repository": item["repository"]["nameWithOwner"]}
                for item in connection["nodes"]]

    @staticmethod
    def next_cursor(connection, seen):
        info = connection.get("pageInfo")
        if not isinstance(info, dict) or type(info.get("hasNextPage")) is not bool:
            raise MetricError("Missing pagination metadata.")
        if not info["hasNextPage"]:
            return None
        cursor = info.get("endCursor")
        if not isinstance(cursor, str) or not cursor or cursor in seen:
            raise MetricError("Invalid or repeated pagination cursor.")
        return cursor


def collect_snapshot(reader, repository, label="Requirement"):
    """Partial link failures preserve usable issue metrics, with explicit N/A FRTC."""
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repository):
        raise MetricError("Repository must be owner/name.")
    issues = reader.issues(repository, label)
    snapshot = {"schema_version": SCHEMA_VERSION, "repository": repository,
                "captured_at": utc_now(), "issues_complete": True,
                "links_complete": False, "issues": issues, "pull_requests": [],
                "source": "Read-only GitHub REST/GraphQL API collection",
                "collection_label": label,
                "warnings": []}
    server_url = getattr(reader, "server_url", None)
    if isinstance(server_url, str):
        snapshot["server_url"] = server_url
    try:
        snapshot["pull_requests"] = reader.pull_requests(repository)
        snapshot["links_complete"] = True
    except (MetricError, KeyError, TypeError) as error:
        # Preserve an actionable, sanitized reason without including server content.
        reason = str(error) if isinstance(error, MetricError) else "Malformed PR-link response."
        snapshot["warnings"].append(reason)
    return validate_snapshot(snapshot)


def display_rate(result):
    if result["percentage"] is None:
        return f"N/A ({result['status']})"
    return f"{result['numerator']}/{result['denominator']} = {result['percentage']:.2f}%"


def safe_text(value):
    """Escape untrusted issue prose before putting it into a Markdown summary."""
    return html.escape(str(value)).replace("|", "&#124;").replace("\n", " ")


def render_report(results):
    """Human-readable summary, with evidence and explicit limitations."""
    first = results[0]
    lines = ["# Requirements metrics - advisory only", "",
             f"Repository: {safe_text(first['repository'])}",
             f"Snapshot (UTC): {safe_text(first.get('captured_at'))}",
             f"Data source: {safe_text(first.get('source'))}",
             f"Definition: {safe_text(first['definition_version'])}", "",
             f"Scope: all {safe_text(first['scope']['label'])}-labelled issues, open and closed, one issue per unit.",
             "No quality finding fails a check or blocks a merge.", "",
             "| Metric | Result | Interpretation |", "| --- | --- | --- |"]
    interpretations = {
        "RCR_TEMPLATE": "Three populated template fields; not semantic completeness.",
        "RSI_CANDIDATE": "Rule candidates only; final RSI requires human review.",
        "FRTC_PR_LINK": "Recorded open/merged PR association; implementation match not verified.",
        "FRTC_DELIVERABLE_LINK": "Recorded PR/Wiki deliverables; one count per issue, with declared required types enforced.",
    }
    for result in results:
        lines.append(f"| {result['metric']} | {display_rate(result)} | {interpretations[result['metric']]} |")
    for warning in sorted({w for result in results for w in result["warnings"]}):
        lines.extend(["", f"Collection warning: {safe_text(warning)}"])
    for result in results:
        lines.extend(["", f"## {result['metric']}", ""])
        if result["metric"] == "RCR_TEMPLATE":
            for item in result["details"]:
                if not item["complete"]:
                    lines.append(f"- Issue #{item['issue']}: missing/placeholder fields: {', '.join(item['missing_sections'])}.")
        elif result["metric"] == "RSI_CANDIDATE":
            lines.append(f"Word list: {safe_text(result['word_list_version'])}. Context-only hints do not enter the rate.")
            for item in result["details"]:
                if not item["assessable"]:
                    lines.append(f"- Issue #{item['issue']}: missing explicit Requirements text; excluded from RSI, not classified clean.")
                for finding in item["candidates"]:
                    lines.append(f"- Issue #{item['issue']}, line {finding['line']}, {finding['rule']} ({safe_text(finding['term'])}): {safe_text(finding['excerpt'])}")
                    lines.append(f"  - Review: {safe_text(finding['reason'])}")
                    lines.append(f"  - Suggestion: {safe_text(finding['suggestion'])}")
            lines.extend(["", "Full context notes and per-issue evidence are in rsi.json. No rule match is not proof of unambiguous prose."])
        else:
            if result["metric"] == "FRTC_DELIVERABLE_LINK":
                lines.extend(["| Association type | Issues / all scoped issues |", "| --- | --- |"])
                for kind, channel in result["associations"].items():
                    if kind in {"pr", "wiki"}:
                        lines.append(f"| {kind.upper()} | {display_rate(channel)} |")
                lines.extend(["", "Association types can overlap; do not add the two percentages. Total coverage counts each issue once."])
                if result["unknown_coverage_issues"]:
                    lines.append(f"Confirmed covered: {result['confirmed_covered_count']}; unknown coverage issues: {result['unknown_coverage_issues']}. Total rate is N/A until missing data is collected.")
                lines.extend(["", "### PR associations", ""])
            for item in result["details"]:
                links = ", ".join(f"PR #{p['pr']} ({p['state']})" for p in item["linked_prs"])
                unknown_pr = item.get("pr_associated", False) is None
                lines.append(f"- Issue #{item['issue']}: {'PR data unavailable' if unknown_pr else links or 'no recorded PR association'}.")
            if result["metric"] == "FRTC_DELIVERABLE_LINK":
                lines.extend(["", "### Wiki deliverable associations", ""])
                for item in result["details"]:
                    for page in item["linked_wiki_pages"]:
                        lines.append(f"- Issue #{item['issue']}, line {page['line']}: {safe_text(page['url'])}")
                    if not item["linked_wiki_pages"]:
                        lines.append(f"- Issue #{item['issue']}: no explicit Wiki deliverable link.")
                lines.extend(["", "### Coverage decisions", ""])
                for item in result["details"]:
                    required = ", ".join(item["required_types"]) or "any supported type"
                    lines.append(f"- Issue #{item['issue']}: {item['coverage_status']}; required: {required}.")
                    for error in item["declaration_errors"]:
                        lines.append(f"  - Declaration warning: {safe_text(error)}")
                lines.extend(["", "Wiki links must appear in Implementation / Implementation Evidence, not merely as a requirement source. Link format/association only: page existence, content, completeness and implementation match have not been verified."])
    return "\n".join(lines) + "\n"


def metric_cli(metric, argv=None):
    """Findings return success; malformed inputs return a visible operational error."""
    parser = argparse.ArgumentParser(description=f"Advisory {metric} requirements metric")
    parser.add_argument("--input", required=True, type=Path, help="Collected JSON snapshot")
    parser.add_argument("--output", type=Path, help="Optional detailed JSON report")
    parser.add_argument("--label", default="Requirement")
    if metric == "rsi":
        parser.add_argument("--word-list", type=Path, default=DEFAULT_WORD_LIST)
    args = parser.parse_args(argv)
    try:
        snapshot = read_json(args.input)
        calculator = {"rcr": calculate_rcr, "rsi": calculate_rsi, "frtc": calculate_frtc}[metric]
        extra = {"word_list": load_word_list(args.word_list)} if metric == "rsi" else {}
        result = calculator(snapshot, args.label, **extra)
        if args.output:
            write_json(args.output, result)
        print(f"{result['metric']}: {display_rate(result)} (advisory only)")
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"{metric.upper()} unavailable: {error}", file=sys.stderr)
        return 2


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    collector = subparsers.add_parser("collect", help="Read-only GitHub snapshot")
    collector.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY"))
    collector.add_argument("--label", default="Requirement")
    collector.add_argument("--api-url", default=os.environ.get("GITHUB_API_URL", "https://github.iu.edu/api/v3"))
    collector.add_argument("--graphql-url", default=os.environ.get("GITHUB_GRAPHQL_URL"))
    collector.add_argument("--output", required=True, type=Path)
    report = subparsers.add_parser("report", help="Combine three calculated reports")
    report.add_argument("--directory", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "collect":
            if not args.repo:
                raise MetricError("Provide --repo owner/name or GITHUB_REPOSITORY.")
            reader = GitHubReader(os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN"),
                                  args.api_url, args.graphql_url)
            snapshot = collect_snapshot(reader, args.repo, args.label)
            write_json(args.output, snapshot)
            print(f"Collected {len(snapshot['issues'])} issues; complete PR links: {snapshot['links_complete']}.")
        else:
            results = [read_json(args.directory / f"{name}.json") for name in ("rcr", "rsi", "frtc")]
            if len({(item["repository"], item.get("captured_at"), item["definition_version"],
                     json.dumps(item["scope"], sort_keys=True))
                    for item in results}) != 1:
                raise MetricError("Reports do not share the same snapshot, scope and definition.")
            write_json(args.directory / "summary.json", {"advisory_only": True, "metrics": results})
            (args.directory / "summary.md").write_text(render_report(results), encoding="utf-8")
            print(f"Advisory reports written to {args.directory}.")
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Requirements metrics unavailable: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
