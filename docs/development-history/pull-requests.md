# Eagle10 Pull Request Archive

This archive documents the pull request history of the Eagle10 textbook marketplace project.

**Total pull requests:** 55

The original pull requests were created in Indiana University's GitHub Enterprise repository.

---

## PR #9: Jtcochra db init

- **Author:** jtcochra
- **Status:** MERGED
- **Created:** 2026-09-02
- **Merged:** 2026-09-02
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/9

### Description

Added functionality to create the SQLite database.

### Reviews

**npnorman — CHANGES_REQUESTED (2026-09-02)**

See my comments left, for COST and renaming to snake_case, and the one below.

I think you should add a section to the README on database schema

```mermaid
erDiagram

    User ||--o{ Purchase : "makes a"
    Textbook ||--o{ Purchase : "associated with"

    User {
        integer id
    }
    Textbook {
        integer id
        string title
        decimal cost
    }
    Purchase {
        integer user_id
        integer textbook_id
    }
```

You should be able to copy this text and add that directly ^^^ Let me know if you cannot!

**jtcochra — COMMENTED (2026-09-02)**

*No written review.*

**jtcochra — COMMENTED (2026-09-02)**

*No written review.*

**npnorman — APPROVED (2026-09-02)**

*No written review.*

### General Comments

*No general comments recorded.*

### Inline Code-Review Comments

**npnorman (2026-09-02)**

- **File:** `flaskr/schema.sql`
- **Line:** 12

COST should be lowercase on line 12

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/9#discussion_r56354)

**npnorman (2026-09-02)**

- **File:** `flaskr/schema.sql`
- **Line:** 17

I think maybe we should move to using snake case just for consistency with our python code.
```
user_id INTEGER REFERENCES User(id),
textbook_id INTEGER REFERENCES Textbook(id)
```

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/9#discussion_r56355)

**jtcochra (2026-09-02)**

- **File:** `flaskr/schema.sql`
- **Line:** 12

good catch

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/9#discussion_r56357)

**jtcochra (2026-09-02)**

- **File:** `flaskr/schema.sql`
- **Line:** 17

I agree

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/9#discussion_r56358)

---

## PR #14: Purchase Page (w/out Stripe)

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-09-03
- **Merged:** 2026-09-04
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/14

### Description

This adds a few pages and some functionality of viewing sold and unsold textbooks and allowing a user to enter their ID and buy a textbook.

This does NOT have any Stripe functionality or testing currently. That will be added in future PRs.

Changes
* Moved db import so routes can access them
* Added routes ("/purchase", "/payment", "/successful-transaction")
* Added a script to load fake data during init-db, this may be removed when we start using testing frameworks
* Added a CSS style for a sold listing on the purchase page
* Added a link to the main page to view the purchase page

### Reviews

**jtcochra — COMMENTED (2026-09-04)**

It looks good Nick.

We can save the SQL test data for later

init is messy

**jtcochra — APPROVED (2026-09-04)**

*No written review.*

### General Comments

*No general comments recorded.*

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #15: Added sell page to textbook marketplace and seller tracking.

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-09-04
- **Merged:** 2026-09-05
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/15

### Description

Closes #6

Added the sell page functionality for the textbook marketplace.

Changes include:

- Added a form for seller ID, textbook title, and cost
     - sell.html
- Added GET/POST handling for the sell page
     - __init__.py
- Added seller ID to the Textbook table as a foreign key
     - schema.sql
- Validates that the seller ID exists before creating a listing
     - __init__.py
- Added a confirmation page after a successful submission
     - sell2.html
- updated fake textbook data to include seller IDs
     - insert_fake_data.sql

I tested valid and invalid seller IDs and confirmed that successfully submitted textbooks appear on the purchase page.

### Reviews

**leiqiu — APPROVED (2026-09-05)**

*No written review.*

### General Comments

**leiqiu (2026-09-05)**

I recommend adding a link to the 'sell' page on the homepage. 

Additionally, it would be helpful to include a 'Back to homepage' link after a user submits.

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/15#issuecomment-72849)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #16: Add user listing review page

- **Author:** leiqiu
- **Status:** MERGED
- **Created:** 2026-09-05
- **Merged:** 2026-09-05
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/16

### Description

- Added a new `/review` page.
- Added a form that allows users to enter a User ID.
- Validates whether the submitted User ID is numeric and exists.
- Displays all textbook listings associated with the selected seller.
- Displays each textbook's status as `For Sale` or `Sold`.
- Added a link to the review page from the home page.
- Updated fake purchase data inserts to use explicit column names.

### Reviews

**stanmeye — APPROVED (2026-09-05)**

Reviewed the changes and tested the review page locally.  Seller listings, sold/for-sale status, and invalid user handling are working as expected.

### General Comments

*No general comments recorded.*

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #17: Add navigation links for sell page

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-09-05
- **Merged:** 2026-09-06
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/17

### Description

Added navigation improvements to the sell page based on team feedback.

Changes include:

- Added a "Sell a textbook" link to the homepage
- Added a "Back to Homepage" link to the submission confirmation page.
- Tested the full navigation flow from the homepage through textbook submission and back to the homepage.

### Reviews

**leiqiu — APPROVED (2026-09-06)**

*No written review.*

### General Comments

*No general comments recorded.*

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #18: Add purchase history to review page

- **Author:** leiqiu
- **Status:** MERGED
- **Created:** 2026-09-07
- **Merged:** 2026-09-07
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/18

### Description

Add purchase history

### Reviews

**npnorman — APPROVED (2026-09-07)**

This looks good.

### General Comments

*No general comments recorded.*

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #19: Creation of internal documentation

- **Author:** jtcochra
- **Status:** MERGED
- **Created:** 2026-09-07
- **Merged:** 2026-09-09
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/19

### Description

- Created internal documentation to keep our procedures and codebase consistent (`documentation.md`)
- Please feel free to suggest additions/deletions.

### Reviews

**npnorman — CHANGES_REQUESTED (2026-09-07)**

This looks good so far.

Please remove `.DS_store` file, and add to the gitignore.

This also reminds me that we should add "Self-Review" to the Contributors section. It could be something like

1. Perform a self-review of all files and changes before making a pull request

This can be extended if you think it needs more context. Let me know what you think.

**npnorman — APPROVED (2026-09-09)**

*No written review.*

### General Comments

**jtcochra (2026-09-07)**

- fixed .gitignore so that it successfully ignores .DS_Store
- renamed `documentation.md` to `internal_documentation.md` for clarity
- added self-check clause for contributors

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/19#issuecomment-72855)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #26: Setup Blank Metrics Workflows for Testing

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-09-16
- **Merged:** 2026-09-16
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/26

### Description

I added some blank workflows so I can do some testing

### Reviews

**leiqiu — APPROVED (2026-09-16)**

*No written review.*

### General Comments

*No general comments recorded.*

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #27: DO NOT APPROVE

- **Author:** npnorman
- **Status:** CLOSED
- **Created:** 2026-09-19
- **Merged:** N/A
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/27

### Description

*No description provided.*

### Reviews

*No reviews recorded.*

### General Comments

**github-actions (2026-09-19)**

Code Coverage %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/27#issuecomment-73152)

**github-actions (2026-09-19)**

Code Coverage %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/27#issuecomment-73153)

**github-actions (2026-09-19)**

Code Coverage %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/27#issuecomment-73154)

**github-actions (2026-09-19)**

Code Coverage %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/27#issuecomment-73155)

**github-actions (2026-09-19)**

Code Coverage %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/27#issuecomment-73156)

**github-actions (2026-09-19)**

Code Coverage %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/27#issuecomment-73157)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #28: Add implementation metric test files

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-09-20
- **Merged:** 2026-10-04
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/28

### Description

Added two sub-folders within tests: performance and robustness.
- tests/performance/eagle_response_time.py
- tests/robustness/eagle_robustness.py

These scripts are being added to prepare for future automated implementation metric measurement.  No automation is being introduced in this PR.  For now, please review the file organization and verify that it does not conflict with the existing test structure.

### Reviews

**npnorman — CHANGES_REQUESTED (2026-09-23)**

Here is my review notes so far
* See comments, is there a way to use schema.sql for the cursor execution?
* Both tests have a lot of shared functionality. Can you put it in `conftest.py` or some new file `utils.py` under tests/, and a new blank file `tests/__init__.py` needs to be added
* I think we should use pytest to evaluate these. To do this, the following needs to be done.
     * filenames should start with `test_`, like `test_eagle_response_time.py`
     * any tests should be defined in function, not directly in the file. Each function that is a test, should start with `test_`, like `def test_response_time():`
     * You can run the tests for now by using `pytest tests/ -v -s` to test them.
     * I would suggest using `assert`, if you haven't already. For example, `assert expected_result = result, "Result is not expected..." will fail if the assert is not true.

Currently, the tests do not run for me, so once they are formatted for pytest, then I will be able to run them and then test them.

If you think we should not use pytest, please leave a comment or talk to me so we can discuss. Good work so far!

**stanmeye — COMMENTED (2026-09-24)**

*No written review.*

**stanmeye — COMMENTED (2026-09-24)**

*No written review.*

**npnorman — CHANGES_REQUESTED (2026-09-28)**

Good work so far! Here are some changes that may help. Please ask questions or give feedback if you disagree with these changes.

## test_eagle_robustness.py
For these tests, you currently have 1 test case, and track failures and passes yourself. Pytest will track all of these for you. For each case, you should make a new function `def test_some_test_case`. So in total you will have 12 test cases.

If there is some overlap between tests, like many of your tests use
```py
run_request_test(
        results,
        1,
        "/review rejects nonnumeric User ID",
        lambda: client.get("/review?user-id=abc"),
    )
```
You can use parametrization. Here is an example with the first two tests. This will run each test separately, but changing the parameters each time.
```py
@pytest.mark.parametrize("number, description, request_function", [
    [1, "/review rejects nonnumeric User ID", "/review?user-id=abc"],
    [2, "/review handles nonexistent User ID", "/review?user-id=9999"]
])
def test_robustness_failure_rate_test(app, client, number, description, request_function):
    """
    Measure the failure rate of the fixed robustness test suite.
    """
    database_path = app.config["DATABASE"]
    seller_id, textbook_id = populate_robustness_database(database_path)
    results = []

    run_request_test(
        results,
        number,
        description,
        lambda: client.get(request_function),
    )
```
If the code does not fit these parameters, make a new test. For example, you may have some parameters for a test called `def test_client_get` and `def test_client_post` for the tests that use `client.get` and `client.post`.

You should then be able to get rid of the "Report results" section from 345 to 378, because pytest will do this for you.

## TL;DR
### test_eagle_robustness.py
1. Split up each test into its own `def test_<case>` function and use parametrization
2. Remove "Report results" section

**leiqiu — COMMENTED (2026-10-02)**

*No written review.*

**stanmeye — COMMENTED (2026-10-03)**

*No written review.*

**stanmeye — COMMENTED (2026-10-03)**

*No written review.*

**npnorman — APPROVED (2026-10-03)**

Looks good!

**leiqiu — APPROVED (2026-10-03)**

*No written review.*

### General Comments

**stanmeye (2026-09-29)**

Updated the robustness test based on your feedback. I split the cases into separate parameterized pytest tests and removed the manual pass/fail tracking and results reporting.  Pytest now collects all 12 robustness cases individually.  The current application passes 6 and fails 6 of those cases, with pytest reporting the failures directly.

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/28#issuecomment-73347)

### Inline Code-Review Comments

**npnorman (2026-09-23)**

- **File:** `tests/performance/eagle_response_time.py`
- **Line:** 51

Can you reference the schema.sql file under flaskr for this instead of using this string?

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/28#discussion_r56801)

**npnorman (2026-09-23)**

- **File:** `tests/robustness/eagle_robustness.py`
- **Line:** 39

Can you reference the schema.sql file under flaskr for this instead of using this string?

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/28#discussion_r56802)

**stanmeye (2026-09-24)**

- **File:** `tests/performance/eagle_response_time.py`
- **Line:** 51

Updated. The test database setup now uses the existing flaskr/schema.sql through the shared pytest fixture in tests/conftest.py.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/28#discussion_r56826)

**stanmeye (2026-09-24)**

- **File:** `tests/robustness/eagle_robustness.py`
- **Line:** 39

Updated. The test database setup now uses the existing flaskr/schema.sql through the shared pytest fixture in tests/conftest.py.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/28#discussion_r56827)

**leiqiu (2026-10-02)**

- **File:** `tests/robustness/test_eagle_robustness.py`
- **Line:** 94

Could we check the expected error response for each case instead of only checking status_code < 500? When all requests are forced to return HTTP 404, all 12 robustness tests still pass. 

This means unavailable endpoints can be reported as passing. Please add assertions for the expected response content/status and relevant database state.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/28#discussion_r56989)

**leiqiu (2026-10-02)**

- **File:** `tests/robustness/test_eagle_robustness.py`
- **Line:** 128

Could we initialize session["textbook_id"] using client.session_transaction() before submitting these requests? 

The application reads the selected textbook from the session, not the form's textbook-id field. 

Without this setup, the tests can pass because of an unrelated missing-session response without actually exercising the invalid-user validation.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/28#discussion_r56990)

**stanmeye (2026-10-03)**

- **File:** `tests/robustness/test_eagle_robustness.py`
- **Line:** 94

Updated the robustness tests to check the expected status and response content instead of only checking status_code , 500.  I also kept the database-state checks for the sell cases to verify invalid requests do not insert a textbook.  The six currently unsupported robustness cases remain failing as part of the baseline.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/28#discussion_r56991)

**stanmeye (2026-10-03)**

- **File:** `tests/robustness/test_eagle_robustness.py`
- **Line:** 128

Updated the transaction tests to initialize session["textbook_id"] with client.session_transaction() before submitting the request.  This ensures the tests reach the intended user ID validation instead of failing because the session value is missing.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/28#discussion_r56992)

---

## PR #29: TEST

- **Author:** npnorman
- **Status:** CLOSED
- **Created:** 2026-09-21
- **Merged:** N/A
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/29

### Description

*No description provided.*

### Reviews

*No reviews recorded.*

### General Comments

**github-actions (2026-09-21)**

Code Coverage %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/29#issuecomment-73160)

**github-actions (2026-09-21)**

Test Pass Rate %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/29#issuecomment-73161)

**github-actions (2026-09-21)**

Code Coverage %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/29#issuecomment-73162)

**github-actions (2026-09-21)**

Test Pass Rate %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/29#issuecomment-73163)

**github-actions (2026-09-21)**

Code Coverage %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/29#issuecomment-73164)

**github-actions (2026-09-21)**

Test Pass Rate %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/29#issuecomment-73165)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #30: TEST

- **Author:** npnorman
- **Status:** CLOSED
- **Created:** 2026-09-23
- **Merged:** N/A
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/30

### Description

*No description provided.*

### Reviews

*No reviews recorded.*

### General Comments

**github-actions (2026-09-23)**

Test Pass Rate %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/30#issuecomment-73243)

**github-actions (2026-09-23)**

Code Coverage %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/30#issuecomment-73244)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #32: Add Metrics Workflow for Testing and Process/Delivery Metrics

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-09-24
- **Merged:** 2026-10-03
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/32

### Description

Requirement: #31 

# Features
* Workflows have been added to collect "rework rate," "test pass rate," and "code coverage."

# File Changes
* `code_coverage.yml` adds a workflow to collect the code coverage metric
* `rework_rate.yml` adds a workflow to collect the rework rate metric
* `test_pass_rate.yml` adds a workflow to collect the test pass rate metric
* report files added to `.gitignore`
* `helper-scripts/__init__.py` added for module purposes
* `helper-scripts/calculate_rework_rate.py` uses the PyGithub module to access the GitHub API and calculate followup commits / total PRs (optionally given a date)
* `helper-scripts/extract_json_results.py` pulls values from JSON files into the terminal so it can be passed to other terminal applications
* `pyproject.toml` added for code coverage testing definitions
* Updated `requirements.txt` to include new requirements
* `tests/__init__.py` added for module purposes

# Tests
N/A

# Expected Results
N/A

### Reviews

**stanmeye — COMMENTED (2026-09-24)**

Looked through all of the metric workflow changes.  Everything else looks good to me.  I left  one question on requirements.txt line 31 about the pytest JSON dependency and its use in test_pass_rate.yml line 36.

**npnorman — COMMENTED (2026-09-24)**

*No written review.*

**stanmeye — COMMENTED (2026-09-24)**

*No written review.*

**stanmeye — APPROVED (2026-09-24)**

Reviewed the metric workflow changes and my previous question has been resolved.

**jtcochra — APPROVED (2026-10-03)**

Looks fine

### General Comments

**github-actions (2026-09-24)**

Code Coverage %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/32#issuecomment-73268)

**github-actions (2026-09-24)**

Test Pass Rate %: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/32#issuecomment-73270)

### Inline Code-Review Comments

**stanmeye (2026-09-24)**

- **File:** `requirements.txt`
- **Line:** 31

Is pytest-json the intended plugin here?  Its documented CLI uses --json=report.json, while test_pass_rate.yml uses --json-report.json.  I found that --json-report is provided by the separate pytest-json-report plugin.  Just want to make sure the dependency and workflow command are using the same plugin.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/32#discussion_r56828)

**npnorman (2026-09-24)**

- **File:** `requirements.txt`
- **Line:** 31

On line 36 of `.github/workflows/test_pass_rate.yml` it uses `run: .venv/bin/pytest tests/ --json=report.json` which should be the `pytest-json`. Does this solve the issue?

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/32#discussion_r56829)

**stanmeye (2026-09-24)**

- **File:** `requirements.txt`
- **Line:** 31

Yes.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/32#discussion_r56830)

---

## PR #34: Add unit tests for sell listing functionality

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-09-25
- **Merged:** 2026-10-03
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/34

### Description

## Description

Adds unit tests for the textbook sell functionality documented in Issue #33.

The sell database logic was moved into a separate `create_listing()` function so that seller validation and textbook listing creation can be tested independently from the Flask route.

Closes #33

## Files Changed

### `flaskr/sell.py`
- Replaced the unused `get_seller_id()` placeholder with `create_listing()`.
- Validates that the submitted seller ID belongs to an existing user.
- Creates the textbook listing and associates it with the seller when validation succeeds.
- Returns `True` when the listing is created and `False` when the seller does not exist.

### `flaskr/__init__.py`
- Updated the `/sell` route to use `create_listing()`.
- Preserved the existing successful submission and invalid user behavior.

### `tests/unit/test_sell.py`
- Added a unit test verifying that a valid seller can create a textbook listing.
- Verifies that the created listing is associated with the correct seller.
- Added a unit test verifying that an invalid seller cannot create a textbook listing.

## Requirements Verified

The unit tests verify applicable behavior from:
- SELL-1: Create Textbook Listing
- SELL-2: Associate Listing with Seller
- SELL-3: Validate Seller

The existing Flask behavior for SELL-4 was also manually checked after the refactor.

## Testing

Run the unit tests with:

`python -m pytest tests/unit/ -v`

Expected result:

`2 passed`

Actual result:

`2 passed in 0.08s`

Manual testing was also performed through the `/sell` page:
- Valid seller ID successfully created a listing and displayed `Item submitted`.
- Invalid seller ID displayed `Invalid User ID`.

### Reviews

**leiqiu — COMMENTED (2026-09-29)**

The refactor looks good, and both unit tests pass locally. I have two suggestions to strengthen the tests around persistence and seller association.

**stanmeye — COMMENTED (2026-09-29)**

*No written review.*

**stanmeye — COMMENTED (2026-09-29)**

*No written review.*

**leiqiu — APPROVED (2026-10-02)**

*No written review.*

**npnorman — CHANGES_REQUESTED (2026-10-03)**

You should add a file to the root folder called `pyproject.toml` with the following content:
```
[tool.pytest.ini_options]
pythonpath = [
  "."
]
```
It will fix the issue when you call `pytest` so you will not have to use `python -m`

**npnorman — APPROVED (2026-10-03)**

*No written review.*

### General Comments

**github-actions (2026-10-03)**

Test Pass Rate %: 1.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/34#issuecomment-73490)

**github-actions (2026-10-03)**

Code Coverage %: 11.11111111111111

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/34#issuecomment-73491)

**stanmeye (2026-10-03)**

Addressed the requested change by adding the pyproject.toml configuration.  I also merged the latest main and resolved the pyproject.toml conflict while preserving the existing coverage configuration.  I verified it with pytest test\unit\test_sell.py -v, and both unit tests pass.

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/34#issuecomment-73492)

### Inline Code-Review Comments

**leiqiu (2026-09-29)**

- **File:** `tests/unit/test_sell.py`
- **Line:** 36

Could we create multiple users and test creating a listing for a seller whose ID is not 1? The current test still passes if the inserted seller_id is accidentally hard-coded to 1. Using another seller would better verify the seller association required by SELL-2

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/34#discussion_r56946)

**leiqiu (2026-09-29)**

- **File:** `tests/unit/test_sell.py`
- **Line:** 41

Could we add a persistence test using a temporary SQLite database file and verify the listing through a second connection after create_listing() returns? The current test reads through the same connection, so it still passes if connection.commit() is removed

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/34#discussion_r56947)

**stanmeye (2026-09-29)**

- **File:** `tests/unit/test_sell.py`
- **Line:** 36

I updated the test to create multiple users and create the listing for seller ID2.  The assertion now verifies that the listing is associated with seller ID2, so the test would fail if the seller ID were accidentally hard-coded to 1.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/34#discussion_r56948)

**stanmeye (2026-09-29)**

- **File:** `tests/unit/test_sell.py`
- **Line:** 41

I updated the valid-seller test to use a temporary SQLite database file and close the original connection after create_listing() returns.  The test then opens a second connection to verify the listing was persisted, so it would fail if the commit were removed.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/34#discussion_r56949)

---

## PR #41: Improve payment input validation

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-10-08
- **Merged:** 2026-10-09
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/41

### Description

## Description
Improves robustness of the payment route by validating the textbook ID before converting it to an integer.

- Handles a missing textbook ID.
- Handles a nonnumeric textbook ID.
- Reduces the Robustness Failure Rate from 50% (6/12 failures) to 33.3% (4/12 failures).

Closes #40

## Files Changed
- `flaskr/__init__.py`
  - Added validation for missing and nonnumeric textbook IDs in the `/payment` route.

## Testing
Run:

`pytest tests\robustness\test_eagle_robustness.py -v`

Expected result:
- 8 tests pass.
- 4 existing robustness tests remain failing.
- All `/payment` robustness tests pass.

### Reviews

**npnorman — APPROVED (2026-10-09)**

This looks good.

### General Comments

**github-actions (2026-10-08)**

Code Coverage %: 81.87919463087249

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/41#issuecomment-73766)

**github-actions (2026-10-08)**

Test Pass Rate %: 0.7333333333333333

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/41#issuecomment-73767)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #43: Automate robustness failure rate collection

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-10-08
- **Merged:** 2026-10-27
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/43

### Description

## Description
Automates collection of the Robustness Failure Rate using the existing robustness test suite.

- Runs the robustness test suite automatically.
- Calculates the failure rate from the pytest JSON report.
- Records the result under the existing `Implementation` ΓåÆ `Robustness-Failure-Rate` metric.
- Comments the collected metric on the pull request.

Closes #42

## Files Changed
- `.github/workflows/robustness_failure_rate.yml`
  - Adds the automated Robustness Failure Rate workflow.
- `helper-scripts/extract_json_results.py`
  - Adds extraction and calculation of the Robustness Failure Rate from pytest results.

## Testing
Ran the existing robustness test suite with JSON output and tested the metric extraction locally.

Expected result:
- The robustness test suite runs automatically.
- The failure rate is calculated as `failed tests / total tests`.
- The current branch baseline produces `0.5` from 6 failed tests out of 12.
- The resulting metric is recorded in the project's metric tracking system.

### Reviews

**jtcochra — APPROVED (2026-10-27)**

*No written review.*

### General Comments

**github-actions (2026-10-08)**

Code Coverage %: 81.25

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/43#issuecomment-73769)

**github-actions (2026-10-08)**

Robustness Failure Rate: 0.5

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/43#issuecomment-73770)

**github-actions (2026-10-08)**

Test Pass Rate %: 0.6

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/43#issuecomment-73771)

**jtcochra (2026-10-27)**

Looks good :+1: 

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/43#issuecomment-74791)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #45: Automate median response time collection

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-10-08
- **Merged:** 2026-10-11
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/45

### Description

## Description
Automates collection of the Median Application Response Time using the existing performance test.

- Runs the response-time performance test automatically.
- Writes the measured median response time to a JSON report.
- Extracts the median response time in milliseconds.
- Records the result under the existing `Implementation` ΓåÆ `Median-Application-Response-Time` metric.
- Comments the collected metric on the pull request.

Closes #44

## Files Changed
- `.github/workflows/median_response_time.yml`
  - Adds the automated Median Application Response Time workflow.
- `tests/performance/test_eagle_response_time.py`
  - Writes the measured median response time to a JSON report.
- `helper-scripts/extract_json_results.py`
  - Adds extraction of the Median Application Response Time from the performance report.

## Testing
Ran the existing performance test locally and verified the generated JSON report and metric extraction.

Expected result:
- The performance test runs successfully.
- The median response time is written to `response-time-report.json`.
- The extractor returns the median response time rounded to three decimal places.
- The resulting metric is recorded in the project's metric tracking system.

### Reviews

**leiqiu — APPROVED (2026-10-11)**

*No written review.*

### General Comments

**github-actions (2026-10-08)**

Median Application Response Time: 7.564 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/45#issuecomment-73777)

**github-actions (2026-10-08)**

Code Coverage %: 81.25

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/45#issuecomment-73778)

**github-actions (2026-10-08)**

Test Pass Rate %: 0.6

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/45#issuecomment-73779)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #48: Refactoring Code to Increase Pylint Score

- **Author:** jtcochra
- **Status:** MERGED
- **Created:** 2026-10-10
- **Merged:** 2026-10-27
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/48

### Description

**Description**
This PR contains modifications to the Python source files in `flaskr/` to comply with PEP 8 standards. Most changes are centered around deleting white space on empty lines, writing docstrings for functions and modules, and ordering import statements.

**Modified files:**
`flaskr/__init__.py`:
* Added module docstring
* Re-ordered import statements
* Removed white space
* Changed occurrences of `!=` to `is not`
* Changed occurrences of `==` to `is`

`flaskr/db.py`:
* Added module docstring
* Added docstrings to functions
* Removed white space
* Re-ordered imports
* Deleted unused parameter `e` from `close_db()`

`flaskr/sell.py`:
* Added module docstring

You can see that my modifications raised the score for our source code in `flaskr/` from 6.31 to 9.79. See outputs below if you are interested.

**Score before modifications:**
```
(.venv) Γ₧£  565-Marketplace-Eagle10 git:(jtcochra-pep8-refactor) Γ£ù pylint flaskr                                                                                                                                      
************* Module flaskr                                                                                                                                                                                          
flaskr/__init__.py:26:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:36:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:39:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:47:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:55:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:58:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:61:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:64:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:68:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:72:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:78:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:81:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:91:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:93:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:96:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                            
flaskr/__init__.py:105:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:108:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:111:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:113:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:119:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:122:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:125:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:128:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:135:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:138:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:141:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:150:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:153:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:157:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:163:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:166:0: C0303: Trailing whitespace (trailing-whitespace)                                                                                                                                           
flaskr/__init__.py:116:26: W0511: TODO: replace with userid from session? (fixme)                                                                                                                                    
flaskr/__init__.py:1:0: C0114: Missing module docstring (missing-module-docstring)                                                                                                                                   
flaskr/__init__.py:9:0: C0116: Missing function or method docstring (missing-function-docstring)                                                                                                                     
flaskr/__init__.py:27:4: C0415: Import outside toplevel (.db) (import-outside-toplevel)                                                                                                                              
flaskr/__init__.py:66:11: C0121: Comparison 'unsold_textbooks_query_result != None' should be 'unsold_textbooks_query_result is not None' (singleton-comparison)
flaskr/__init__.py:70:11: C0121: Comparison 'sold_textbooks_query_result != None' should be 'sold_textbooks_query_result is not None' (singleton-comparison)
flaskr/__init__.py:109:11: C0121: Comparison 'current_textbook_query_results == None' should be 'current_textbook_query_results is None' (singleton-comparison)
flaskr/__init__.py:139:11: C0121: Comparison 'current_user_id == None' should be 'current_user_id is None' (singleton-comparison)                                                                                    
flaskr/__init__.py:155:11: C0121: Comparison 'verify_textbook_result == None' should be 'verify_textbook_result is None' (singleton-comparison)
flaskr/__init__.py:173:4: R1710: Either all return statements in a function should return an expression, or none of them should. (inconsistent-return-statements)
flaskr/__init__.py:9:0: R0915: Too many statements (83/50) (too-many-statements)
flaskr/__init__.py:4:0: C0411: standard import "sqlite3.Connection" should be placed before third party import "flask.Flask" (wrong-import-order)
************* Module flaskr.db                       
flaskr/db.py:27:0: C0303: Trailing whitespace (trailing-whitespace)                                       
flaskr/db.py:1:0: C0114: Missing module docstring (missing-module-docstring)
flaskr/db.py:6:0: C0116: Missing function or method docstring (missing-function-docstring)
flaskr/db.py:16:0: C0116: Missing function or method docstring (missing-function-docstring)
flaskr/db.py:16:13: W0613: Unused argument 'e' (unused-argument)                                          
flaskr/db.py:22:0: C0116: Missing function or method docstring (missing-function-docstring)
flaskr/db.py:42:0: C0116: Missing function or method docstring (missing-function-docstring)
flaskr/db.py:3:0: C0411: standard import "datetime.datetime" should be placed before third party import "click" (wrong-import-order)                                                                                 
************* Module flaskr.sell                     
flaskr/sell.py:1:0: C0114: Missing module docstring (missing-module-docstring)

------------------------------------------------------------------                                        
Your code has been rated at 6.31/10 (previous run: 6.31/10, +0.00)
```

**Score after proposed modifications:**
```
(.venv) Γ₧£  flaskr git:(jtcochra-pep8-refactor) Γ£ù pylint .
************* Module flaskr
__init__.py:119:26: W0511: TODO: replace with userid from session? (fixme)
__init__.py:176:4: R1710: Either all return statements in a function should return an expression, or none of them should. (inconsistent-return-statements)
__init__.py:12:0: R0915: Too many statements (82/50) (too-many-statements)

------------------------------------------------------------------
Your code has been rated at 9.79/10 (previous run: 6.31/10, +3.48)
```

Please feel free to verify that my proposed changes in fact give a score of 9.79 on your machines as well:
```bash
git checkout jtcochra-pep8-refactor
source .venv/bin/activate
pylint flaskr
```

### Reviews

**stanmeye — CHANGES_REQUESTED (2026-10-10)**

The Pylint improvements look good and I was able to verify the 9.79/10 score locally.  However, manual testing and the test suite identified a regression caused by the `close_db()` signature change.  The home page returns an HTTP 500 error, and the test suite currently reports 13 failed and 2 passed.  I left an inline comment with the details of the issue.

**stanmeye — APPROVED (2026-10-26)**

Re-reviewed after the requested changes. The `close_db()` teardown issue has been corrected, and the branch was updated with the current `main`.

Verified locally:
- Full test suite: 57/57 passed
- Pylint: 9.68/10
- Current `main` Pylint comparison: 6.65/10
- GitHub Actions checks passed

The requested changes have been addressed and the refactor is functioning correctly with the current codebase.

### General Comments

**github-actions (2026-10-10)**

Code Coverage %: 73.8255033557047

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/48#issuecomment-74005)

**github-actions (2026-10-10)**

Test Pass Rate %: 0.13333333333333333

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/48#issuecomment-74006)

**jtcochra (2026-10-12)**

@stanmeye I reinstated the `e` parameter into `close_db()`.

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/48#issuecomment-74099)

**github-actions (2026-10-26)**

Code Coverage %: 93.94

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/48#issuecomment-74719)

**github-actions (2026-10-26)**

Median Application Response Time: 7.447 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/48#issuecomment-74720)

**github-actions (2026-10-26)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/48#issuecomment-74721)

### Inline Code-Review Comments

**stanmeye (2026-10-10)**

- **File:** `flaskr/db.py`
- **Line:** 19

Removing the parameter from `close_db()` breaks Flask's teardown callback.  During manual testing, the application starts, but requesting `/` returns HTTP 500 with `TypeError: close_db() takes 0 positional arguments but 1 was given`.  Flask passes the teardown exception argument when calling this registered function, so the callback needs to continue accepting that argument.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/48#discussion_r57084)

---

## PR #50: Unit tests shall cover the Purchase and Flask (__init__.py) functionality >= 50%

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-10-10
- **Merged:** 2026-10-11
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/50

### Description

Closes #39 

This adds unit tests for the purchase related functionality as well as for the index page.

# Files Changed
* `flaskr/__init__.py` removed redundant check for textbook id and added a check for valid user id
* `db.py` fake data insertion was removed
* `flaskr/insert_fake_data.sql` was removed because it is no longer needed
* `tests/conftest.py` cursor and connection fixtures were added to access the testing database in pytest tests
* `tests/unit/__init__.py` was added for pylint functionality
* `tests/unit/test_index.py` response tests were added
* `tests/unit/test_purchase.py` test cases for purchase related functionality was added including purchase, payment, and successful transaction

# Tests
* `test_index_base_url_response`
* `test_index_response`
* `test_purchase_pages_get_responses`
* `test_successful_transaction_page_post`
* `test_payment_page_with_no_textbook_id`
* `test_payment_page_with_valid_textbook_id`
* `test_payment_page_with_invalid_textbook_id`
* `test_successful_transaction_page_handles_valid_user_id`
* `test_successful_transaction_page_handles_invalid_user_id`
* `test_successful_transaction_with_invalid_textbook`
* `test_successful_transaction_with_valid_textbook`
* `test_successful_transaction_with_bought_textbook`

Run using `pytest .\tests\unit\test_index.py` and `pytest .\tests\unit\test_purchase.py`

All tests listed should pass
Total 35 pass / 4 fail, expected

Failing:
* tests/robustness/test_eagle_robustness.py::test_robustness_payment_request
* tests/robustness/test_eagle_robustness.py::test_robustness_successful_transaction
* tests/robustness/test_eagle_robustness.py::test_robustness_sell_request
* tests/robustness/test_eagle_robustness.py::test_robustness_sell_request

### Reviews

**stanmeye — CHANGES_REQUESTED (2026-10-10)**

The new unit tests meet the primary requirement of #39, and I verified locally that all 26 unit tests pass with 74% total coverage, exceeding the 50% requirement. 

I did find a regression in the `/payment` handling where a missing `textbook-id` no longer returns the behavior currently on `main`, which is also caught by the existing robustness test.  I also left a question regarding whether removing the development seed data is intended as part of this requirement. 

Requesting changes for the `/payment` regression.  Once that is addressed, I can re-review.

**npnorman — COMMENTED (2026-10-11)**

*No written review.*

**stanmeye — APPROVED (2026-10-11)**

Reviewed the requested changes.  The `/payment` missing textbook ID behavior has been restored, and the fake-data removal has been reverted.  I ran the full test suite with 36 passed and 3 previously identified robustness failures, and the unit suite passes 26/26 with 73% coverage, exceeding the 50% requirement for #39.  Approved.

### General Comments

**github-actions (2026-10-10)**

Test Pass Rate %: 0.8974358974358975

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/50#issuecomment-74008)

**github-actions (2026-10-10)**

Code Coverage %: 91.21621621621621

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/50#issuecomment-74009)

**github-actions (2026-10-11)**

Test Pass Rate %: 0.9230769230769231

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/50#issuecomment-74011)

**github-actions (2026-10-11)**

Code Coverage %: 91.33333333333333

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/50#issuecomment-74012)

**github-actions (2026-10-11)**

Test Pass Rate %: 0.9230769230769231

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/50#issuecomment-74013)

**github-actions (2026-10-11)**

Code Coverage %: 90.13157894736842

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/50#issuecomment-74014)

### Inline Code-Review Comments

**stanmeye (2026-10-10)**

- **File:** `flaskr/__init__.py`
- **Line:** 85

This removes the missing textbook ID handling that is currently on `main`.  A request to `/payment` without `textbook-id` currently returns `Textbook ID is required`, but this change causes it to return `Invalid textbook ID` instead.  The existing robustness test catches this regression.  Since this PR is adding unit tests for the existing functionality, I don't think we should change the production behavior to match the new test unless that behavior change was agreed upon as  part of the requirement.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/50#discussion_r57085)

**stanmeye (2026-10-10)**

- **File:** `flaskr/db.py`
- **Line:** 29

Is removing `insert_fake_data.sql` intended as part of #39?  The test fixture creates its own temporary database and loads `schema.sql` directly, so the unit tests don't appear to require removing the fake-data loading from `init_db()`.  Since this changes the behavior of `flask --app flaskr init-db`, I wanted to verify that removing the development seed data is intended for this requirement.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/50#discussion_r57086)

**npnorman (2026-10-11)**

- **File:** `flaskr/db.py`
- **Line:** 29

Alright, yes I don't think it is a necessary change. I will revert this and add it to the backlog.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/50#discussion_r57087)

---

## PR #52: Add unit tests for review page functionality

- **Author:** leiqiu
- **Status:** MERGED
- **Created:** 2026-10-11
- **Merged:** 2026-10-11
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/52

### Description

## Description

Adds 13 unit test cases for the `/review` page, following the existing purchase/index test pattern and reusing the `client`, `connection`, and `cursor` fixtures from `tests/conftest.py`.

## Files Changed

- `tests/unit/test_review.py`
  - Verifies that GET renders the User ID form and POST returns HTTP 405.
  - Checks empty, nonnumeric, fractional, zero, negative, and nonexistent User IDs.
  - Checks empty-state messages for an existing user with no purchases or listings.
  - Verifies that only the selected seller's listings are shown with the correct `Sold` / `For Sale` status.
  - Verifies purchase details and excludes other users' purchases and unpurchased books, both with and without the selected user's own listings.

## Testing

Run from the repository root with the virtual environment activated:

```bash
python -m pytest tests/unit/test_review.py -q
python -m pytest tests/unit/ -q
python -m pytest tests/ -q
```

Local results (Windows, Python 3.12.12):

| Test scope | Result |
| --- | --- |
| New review-page tests | 13 passed |
| All unit tests | 39 passed |
| Full test suite | 49 passed, 3 failed |

Expected result: all new review-page tests and existing unit tests pass. The full suite retains the same three pre-existing robustness failures on `main`:

- `/successful-transaction`: missing User ID returns a different error message than expected.
- `/sell`: nonnumeric cost is not rejected as expected.
- `/sell`: missing title raises a SQLite NOT NULL constraint error.

No new test failures were introduced.

Closes #53


### Reviews

**stanmeye — APPROVED (2026-10-11)**

Reviewed and tested locally.  All 13 new Review page tests pass, the full unit suite passes 39/39, and unit-test coverage is 88% overall, exceeding the 50% requirement in #53.  The full test suite produced the expected 49 passed / 3 pre-existing robustness failures, with no new regressions identified.  `test_review.py` also passes Pylint at 10.00/10. 

Approved.

### General Comments

**github-actions (2026-10-11)**

Test Pass Rate %: 0.9423076923076923

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/52#issuecomment-74018)

**github-actions (2026-10-11)**

Code Coverage %: 94.07894736842105

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/52#issuecomment-74019)

**github-actions (2026-10-11)**

Median Application Response Time: 7.613 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/52#issuecomment-74020)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #55: Implementing Safety Tool

- **Author:** jtcochra
- **Status:** CLOSED
- **Created:** 2026-10-12
- **Merged:** N/A
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/55

### Description

 **Added Feature**: This implements the [Safety](https://www.getsafety.com/cli) tool which is used to scan vulnerabilities in our dependencies and acts as our second [design metric](https://docs.google.com/document/d/14ezlGgEQKo_km2CMac0AGV13Zp4BByQhwnGJXNx4fMA/edit?tab=t.0) for our project.

**Changes:**
`requirements.txt`: added Safety and its dependencies
`.safety-project.ini`: this is used by the tool for metadata about our project.

**To use:**
The tool is pretty simple to use. to setup, you will first need to install it:
```bash
pip install -r requirements.txt
```
Then, execute `safety`, you will be prompted to login or create an account:
```bash
safety auth
```
After doing this, you can scan our project by using:
```bash
safety scan
```


### The information below was provided by Safety itself for this PR, and so I left it at the bottom here in case it is useful.
------------------------------------------------------------------------------------------------------------------------

Safety CLI 3 - Vulnerability Scanning for Secure Python Development

 Leverage the most comprehensive vulnerability data available to secure your
 projects against vulnerable and malicious packages. Safety CLI is a Python
 dependency vulnerability scanner that enhances software supply chain security
 at every stage of development.

 Documentation: https://docs.safetycli.com
 Contact: support@safetycli.com

 Usage: safety [OPTIONS] COMMAND [ARGS]...

Γò¡ΓöÇ Commands ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓò«
Γöé                                                                              Γöé
Γöé auth                    Authenticate Safety CLI to perform scans. Your       Γöé
Γöé                         default browser will automatically open to           Γöé
Γöé                         https://platform.safetycli.com.                      Γöé
Γöé                                                                              Γöé
Γöé                         Example:                                             Γöé
Γöé                           safety auth login                                  Γöé
Γöé                                                                              Γöé
Γöé                         For headless authentication, you will receive a URL  Γöé
Γöé                         to paste into an external browser.                   Γöé
Γöé                                                                              Γöé
Γöé                         Example:                                             Γöé
Γöé                           safety auth login --headless                       Γöé
Γöé                                                                              Γöé
Γöé scan                    Scans a Python project directory.                    Γöé
Γöé                         Example: safety scan to scan the current directory   Γöé
Γöé                                                                              Γöé
Γò░ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓò»
Γò¡ΓöÇ Utility commands ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓò«
Γöé                                                                              Γöé
Γöé alert                   \[deprecated] Create GitHub pull requests or GitHub  Γöé
Γöé                         issues using a `safety check` json report file.      Γöé
Γöé                         Being replaced by newer features.                    Γöé
Γöé                         Example: safety alert --check-report                 Γöé
Γöé                         your-report.json --key API_KEY github-pr --repo      Γöé
Γöé                         my-org/my-repo --token github-token                  Γöé
Γöé                                                                              Γöé
Γöé check                   \[deprecated] Find vulnerabilities at target files   Γöé
Γöé                         or environments. Now replaced by safety scan, and    Γöé
Γöé                         will be unsupported beyond 1 May 2024.               Γöé
Γöé                         Example: safety check -r requirements.txt            Γöé
Γöé                                                                              Γöé
Γöé check-updates           Check for version updates to Safety CLI.             Γöé
Γöé                         Example: safety check-updates                        Γöé
Γöé                                                                              Γöé
Γöé configure               Set up global configurations for Safety CLI,         Γöé
Γöé                         including proxy settings and organization details.   Γöé
Γöé                         Example: safety configure --proxy-host 192.168.0.1   Γöé
Γöé                                                                              Γöé
Γöé generate                Generate a boilerplate Safety CLI policy file for    Γöé
Γöé                         customized security policies.                        Γöé
Γöé                         Note: Safety Platform policies will override any     Γöé
Γöé                         local policy files found                             Γöé
Γöé                         Example: safety generate policy_file                 Γöé
Γöé                                                                              Γöé
Γöé license                 \[deprecated] Find licenses at target files or       Γöé
Γöé                         environments. This command will be replaced by       Γöé
Γöé                         safety scan, and will be unsupported beyond 1 May    Γöé
Γöé                         2024.                                                Γöé
Γöé                         Example: safety license -r requirements.txt          Γöé
Γöé                                                                              Γöé
Γöé validate                Verify that a local policy file is valid. NAME is    Γöé
Γöé                         the name of the file type to validate. Valid values  Γöé
Γöé                         are: policy_file                                     Γöé
Γöé                                                                              Γöé
Γò░ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓò»
Γò¡ΓöÇ Beta Commands ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓò«
Γöé                                                                              Γöé
Γöé These commands are experimental and part of our commitment to delivering     Γöé
Γöé innovative features. As we refine functionality, they may be significantly   Γöé
Γöé altered or, in rare cases, removed without prior notice. We welcome your     Γöé
Γöé feedback and encourage cautious use.                                         Γöé
Γöé                                                                              Γöé
Γöé codebase                [BETA] Manage your Safety Codebase integration.      Γöé
Γöé                         Example: safety codebase init                        Γöé
Γöé                                                                              Γöé
Γöé firewall                [BETA] Manage Safety Firewall settings.              Γöé
Γöé                                                                              Γöé
Γöé init                    [BETA] Used to install Safety Firewall globally, or  Γöé
Γöé                         to initialize a codebase in the current directory.   Γöé
Γöé                         Example: safety init                                 Γöé
Γöé                                                                              Γöé
Γöé npm                     [BETA] Run npm commands protected by Safety          Γöé
Γöé                         firewall.                                            Γöé
Γöé                         Example: safety npm list                             Γöé
Γöé                                                                              Γöé
Γöé pip                     [BETA] Run pip commands protected by Safety          Γöé
Γöé                         firewall.                                            Γöé
Γöé                         Example: safety pip list                             Γöé
Γöé                                                                              Γöé
Γöé poetry                  [BETA] Run poetry commands protected by Safety       Γöé
Γöé                         firewall.                                            Γöé
Γöé                         Example: safety poetry add httpx                     Γöé
Γöé                                                                              Γöé
Γöé uv                      [BETA] Run uv commands protected by Safety firewall. Γöé
Γöé                         Example: safety uv pip list                          Γöé
Γöé                                                                              Γöé
Γò░ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓò»

                                    Options
ΓöÅΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓö│ΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöô
Γöâ                                  Γöâ                                           Γöâ
ΓöíΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓòçΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓöüΓö⌐
Γöé ['--stage']                      Γöé Assign a development lifecycle stage to   Γöé
Γöé                                  Γöé your scan (default: development).         Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé This labels the scan and its findings in  Γöé
Γöé                                  Γöé Safety Platform with this stage.          Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé Example: safety --stage production scan   Γöé
Γö£ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓö╝ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöñ
Γöé ['--key']                        Γöé The API key required for cicd stage or    Γöé
Γöé                                  Γöé production stage scans.                   Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé For development stage scans unset the API Γöé
Γöé                                  Γöé key and authenticate using safety auth.   Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé Tip: the API key can also be set using    Γöé
Γöé                                  Γöé the environment variable: SAFETY_API_KEY  Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé Example: safety --key API_KEY scan        Γöé
Γö£ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓö╝ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöñ
Γöé ['--proxy-host']                 Γöé Specify a proxy host for network          Γöé
Γöé                                  Γöé communications.                           Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé Note: proxy details can be set globally   Γöé
Γöé                                  Γöé in a config file.                         Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé See safety configure --help               Γöé
Γö£ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓö╝ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöñ
Γöé ['--proxy-port']                 Γöé Set the proxy port (default: 80).         Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé Note: proxy details can be set globally   Γöé
Γöé                                  Γöé in a config file.                         Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé See safety configure --help               Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé  Requires: [ proxy_host ]                 Γöé
Γö£ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓö╝ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöñ
Γöé ['--proxy-protocol']             Γöé Choose the proxy protocol (default:       Γöé
Γöé                                  Γöé https).                                   Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé Note: proxy details can be set globally   Γöé
Γöé                                  Γöé in a config file.                         Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé See safety configure --help               Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé  Requires: [ proxy_host ]                 Γöé
Γö£ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓö╝ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöñ
Γöé ['--disable-optional-telemetry'] Γöé Opt-out of sending optional telemetry     Γöé
Γöé                                  Γöé data. Anonymized telemetry data will      Γöé
Γöé                                  Γöé remain.                                   Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé Example: safety                           Γöé
Γöé                                  Γöé --disable-optional-telemetry scan         Γöé
Γö£ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓö╝ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöñ
Γöé ['--debug']                      Γöé Enable debug mode for detailed output.    Γöé
Γöé                                  Γöé                                           Γöé
Γöé                                  Γöé Example: safety --debug scan              Γöé
Γö£ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓö╝ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöñ
Γöé ['--version']                    Γöé Show the version and exit.                Γöé
Γö£ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓö╝ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöñ
Γöé ['--help']                       Γöé Show this message and exit.               Γöé
ΓööΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓö┤ΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÇΓöÿ

 Safety CLI version: 3.8.1
 Documentation: https://docs.safetycli.com

 Made with love by Safety Cybersecurity
 https://safetycli.com
 support@safetycli.com

### Reviews

*No reviews recorded.*

### General Comments

**github-actions (2026-10-12)**

Code Coverage %: 94.07894736842105

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/55#issuecomment-74046)

**github-actions (2026-10-12)**

Test Pass Rate %: 0.9423076923076923

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/55#issuecomment-74047)

**github-actions (2026-10-12)**

Median Application Response Time: 7.590 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/55#issuecomment-74048)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #59: added rounding and ensured percentage was correct

- **Author:** npnorman
- **Status:** CLOSED
- **Created:** 2026-10-13
- **Merged:** N/A
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/59

### Description

*No description provided.*

### Reviews

*No reviews recorded.*

### General Comments

**github-actions (2026-10-13)**

Test Pass Rate %: 0.9423076923076923

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/59#issuecomment-74103)

**github-actions (2026-10-13)**

Code Coverage %: 94.08

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/59#issuecomment-74104)

**github-actions (2026-10-13)**

Median Application Response Time: 7.816 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/59#issuecomment-74105)

**github-actions (2026-10-13)**

Code Coverage %: 94.08

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/59#issuecomment-74107)

**github-actions (2026-10-13)**

Median Application Response Time: 7.532 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/59#issuecomment-74109)

**github-actions (2026-10-13)**

Test Pass Rate %: 94.23

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/59#issuecomment-74110)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #60: Code Coverage and Test Pass Rate Metric Comments Shall be Formatted Correctly

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-10-13
- **Merged:** 2026-10-13
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/60

### Description

Closes #46 

# Features
* The code coverage and test pass rate generated comments on PRs are now rounded to 2 decimal points
* The code coverage and test pass rate generated comments on PRs are now accurate percentages, (e.g. 70%, not 0.7)

# Files Changed
* `helper-scripts/extract_json_results.py` rounding and correct percentage logic added

# Tests
* No tests added and no code changed affecting the tests
* Expected 3 fail, 49 pass

### Reviews

**leiqiu — APPROVED (2026-10-13)**

*No written review.*

### General Comments

**github-actions (2026-10-13)**

Code Coverage %: 94.08

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/60#issuecomment-74111)

**github-actions (2026-10-13)**

Median Application Response Time: 7.668 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/60#issuecomment-74112)

**github-actions (2026-10-13)**

Test Pass Rate %: 94.23

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/60#issuecomment-74113)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #61: Test Pass Rate and Code Coverage Metrics Shall Be Collected Weekly on the Main Development Branch

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-10-13
- **Merged:** 2026-10-27
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/61

### Description

Closes #58 

# Features
* Test pass rate and Code coverage metrics will be collected weekly on Sunday at 00:00 UTC on the main development branch

# Files Changed
* `.github/workflows/code_coverage.yml` added schedule to run on Sunday at 00:00 UTC on the main branch
* `.github/workflows/test_pass_rate.yml`added schedule to run on Sunday at 00:00 UTC on the main branch

# Tests
* No tests added and no code changed affecting the tests
* Expected 3 fail, 49 pass

### Reviews

**stanmeye — APPROVED (2026-10-13)**

Reviewed and tested locally.  Both existing pull request triggers remain intact, and the new `0 0 * * 0` schedule adds weekly Sunday runs at 00:00 UTC.  The existing event condition ensures PR comments are still posted for pull request runs but skipped for scheduled runs, as required by #58.  The full test suite produced the expected 49 passed / 3 pre-existing robustness failures, with no new regressions identified.  

Approved.

### General Comments

**github-actions (2026-10-13)**

Median Application Response Time: 7.671 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/61#issuecomment-74114)

**github-actions (2026-10-13)**

Code Coverage %: 94.07894736842105

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/61#issuecomment-74115)

**github-actions (2026-10-13)**

Test Pass Rate %: 0.9423076923076923

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/61#issuecomment-74116)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #63: Fix remaining robustness test failures

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-10-17
- **Merged:** 2026-10-17
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/63

### Description

## Description
Resolves the remaining robustness test failures and reduces the Robustness Failure Rate from 25% to 0%.

The application now properly handles:
- Missing User ID on `/successful-transaction`
- Nonnumeric cost on `/sell`
- Missing title on `/sell`

Invalid sell input is rejected before a textbook is inserted into the database.

## Files Changed

### `flaskr/__init__.py`
- Added handling for a missing User ID on `/successful-transaction`.
- Replaced the bare exception handler for User ID conversion with specific `TypeError` and `ValueError` handling.
- Added validation for missing textbook titles on `/sell`.
- Added validation for nonnumeric textbook costs on `/sell`.

### `tests/unit/test_purchase.py`
- Updated the invalid User ID test to separate missing User ID behavior from other invalid values.
- Added a unit test verifying that a missing User ID returns `User ID is required`.

## Testing
Robustness tests:
`pytest -v tests\robustness\test_eagle_robustness.py`

Expected result:
- 12 passed
- 0 failed
- Robustness Failure Rate: 0%

Full test suite:
`pytest -v`

Expected result:
- 52 passed
- 0 failed

## Issue
Closes #62

### Reviews

**leiqiu — CHANGES_REQUESTED (2026-10-17)**

*No written review.*

**stanmeye — COMMENTED (2026-10-17)**

*No written review.*

**stanmeye — COMMENTED (2026-10-17)**

*No written review.*

**leiqiu — APPROVED (2026-10-17)**

*No written review.*

### General Comments

**github-actions (2026-10-17)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/63#issuecomment-74292)

**github-actions (2026-10-17)**

Code Coverage %: 93.75

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/63#issuecomment-74293)

**github-actions (2026-10-17)**

Median Application Response Time: 7.826 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/63#issuecomment-74294)

**github-actions (2026-10-17)**

Code Coverage %: 93.87

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/63#issuecomment-74303)

**github-actions (2026-10-17)**

Median Application Response Time: 7.663 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/63#issuecomment-74304)

**github-actions (2026-10-17)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/63#issuecomment-74305)

### Inline Code-Review Comments

**leiqiu (2026-10-17)**

- **File:** `flaskr/__init__.py`
- **Line:** 195

Could we reject non-finite costs such as "NaN" and "inf" using math.isfinite(), and save the parsed number instead of the original string? Please also add tests to ensure invalid costs do not create a listing.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/63#discussion_r57208)

**leiqiu (2026-10-17)**

- **File:** `flaskr/__init__.py`
- **Line:** 191

Could we reject empty and whitespace-only titles? The current check only handles a missing field. Submitting title="" or title="   " still returns Item submitted and creates a listing without a meaningful title. A check such as if not title or not title.strip(): would cover these cases. Please add tests for both inputs and verify that no textbook is inserted.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/63#discussion_r57209)

**stanmeye (2026-10-17)**

- **File:** `flaskr/__init__.py`
- **Line:** 195

Addressed.  The cost is now converted to a float and the parsed value is used when creating the listing.  I also added `math.isfinite()` validation to reject `NaN`, positive infinity, and negative infinity.  Robustness tests were added for all three cases and verify that invalid costs do not create a textbook listing.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/63#discussion_r57210)

**stanmeye (2026-10-17)**

- **File:** `flaskr/__init__.py`
- **Line:** 191

Addressed.  The sell route now rejects missing, empty, and whitespace-only titles.  I also added robustness tests for empty and whitespace-only titles, with each test verifying that an invalid request does not create a textbook listing.


[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/63#discussion_r57211)

---

## PR #64: Automate cyclomatic complexity metric

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-10-17
- **Merged:** 2026-10-26
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64

### Description

## Description
Automates the Cyclomatic Complexity metric for Issue #56 using Radon.

The workflow measures the Flask application code in `flaskr`, includes nested Flask route functions using `--show-closures`, reports the full complexity results in the GitHub Actions job summary, and records the average complexity in the metrics branch.

## Files Changed
- `.github/workflows/cyclomatic_complexity.yml`
  - Adds the automated Cyclomatic Complexity GitHub Actions workflow.
  - Runs on pull requests to `main` and through manual workflow dispatch.
  - Reports individual block complexity and the overall average.
  - Appends the average to `McCabe-Cyclomatic-Complexity` in `metrics.json`.

- `helper-scripts/extract_json_results.py`
  - Adds support for extracting and calculating average cyclomatic complexity from Radon JSON output.

- `requirements.txt`
  - Adds Radon 6.0.1.

## Testing
Ran:

`python -m pytest`

Result:
- 49 passed
- 3 pre-existing robustness failures unrelated to this issue

Manual metric test:

`radon cc flaskr -s -a --show-closures`

Result:
- 13 blocks analyzed
- Average complexity: 2.769230769230769 (Rank A)
- Maximum complexity: 7 (Rank B)

The JSON extraction was also tested locally and returned an average metric value of `2.77`.

## Expected Results
The Cyclomatic Complexity workflow should run automatically on pull requests to `main`, report the detailed Radon results, and record the average complexity in the metrics branch.

Closes #56

### Reviews

**npnorman — CHANGES_REQUESTED (2026-10-25)**

See my comment about the one-line change. Otherwise, looks good!

**stanmeye — COMMENTED (2026-10-26)**

*No written review.*

**npnorman — APPROVED (2026-10-26)**

*No written review.*

### General Comments

**github-actions (2026-10-17)**

Average Cyclomatic Complexity: 

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74295)

**github-actions (2026-10-17)**

Code Coverage %: 94.08

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74296)

**github-actions (2026-10-17)**

Test Pass Rate %: 94.23

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74297)

**github-actions (2026-10-17)**

Median Application Response Time: 7.633 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74298)

**github-actions (2026-10-17)**

Test Pass Rate %: 94.23

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74299)

**github-actions (2026-10-17)**

Code Coverage %: 94.08

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74300)

**github-actions (2026-10-17)**

Average Cyclomatic Complexity: 2.77

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74301)

**github-actions (2026-10-17)**

Median Application Response Time: 7.651 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74302)

**github-actions (2026-10-26)**

Average Cyclomatic Complexity: 

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74705)

**github-actions (2026-10-26)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74706)

**github-actions (2026-10-26)**

Median Application Response Time: 7.565 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74708)

**github-actions (2026-10-26)**

Code Coverage %: 93.87

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74710)

**github-actions (2026-10-26)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74723)

**github-actions (2026-10-26)**

Median Application Response Time: 7.498 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74725)

**github-actions (2026-10-26)**

Code Coverage %: 93.87

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74726)

**github-actions (2026-10-26)**

Average Cyclomatic Complexity: 3.15

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#issuecomment-74727)

### Inline Code-Review Comments

**npnorman (2026-10-25)**

- **File:** `.github/workflows/cyclomatic_complexity.yml`
- **Line:** 35

You can use `.venv/bin/radon cc flaskr -s -a --show-closures -j > cc-report.json` instead. Likewise for the next line.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#discussion_r57386)

**stanmeye (2026-10-26)**

- **File:** `.github/workflows/cyclomatic_complexity.yml`
- **Line:** 35

I tried this change, but the Cyclomatic Complexity workflow failed on the self-hosted runner with `.venv/bin/radon: No such file or directory`.  This was the same issue I encountered during the initial implementation, which is why the workflow to use `.venv/bin/python -m radon`.  The Python module invocation works successfully on the runner.  

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/64#discussion_r57397)

---

## PR #66: Add Advisory Automation for Requirements Metrics

- **Author:** leiqiu
- **Status:** MERGED
- **Created:** 2026-10-26
- **Merged:** 2026-10-31
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66

### Description

## Summary
Add read-only, advisory automation for requirements metric collection and reporting.

The automation measures all Requirement-labelled issues, including open and closed issues, and supports PR and Wiki deliverable associations.

## Related Issue
Closes #65

## Changes

### Metric calculation
- Calculate RCR_TEMPLATE from the populated Stakeholder(s), Requirements, and Implementation fields.
- Calculate RSI_CANDIDATE using a versioned word list with explanations and suggested improvements.
- Calculate FRTC_DELIVERABLE_LINK using formally associated open/merged PRs or explicit Wiki deliverables.
- Report PR and Wiki associations separately without double-counting overall coverage.
- Retain documentation requirements, such as #2 and #4, in the measurement scope.
- Exclude Wiki links used only as requirement sources or references.
- Require every declared deliverable type when an issue specifies Required Types.

### Collection and reporting
- Collect one shared snapshot for all three metrics.
- Support paginated GitHub issue and PR-link collection.
- Generate JSON reports and a human-readable Markdown summary.
- Include timestamps, rule versions, numerators, denominators, and per-issue evidence.
- Report unavailable collection data explicitly rather than treating it as zero.

### GitHub Actions
- Run on issue changes, PR changes, Wiki creation/edits, weekly scheduling, and manual dispatch.
- Use read-only repository permissions.
- Execute trusted default-branch scripts rather than PR-head code.
- Publish an advisory Job Summary and downloadable report artifacts.
- Keep findings non-blocking without modifying issues, PRs, labels, or application behavior.

## Files Included
This PR contains only the following six runtime files:

1. `helper-scripts/requirements_metrics.py`
   - Shared collection, parsing, calculation, and reporting logic.
2. `helper-scripts/calculate_rcr.py`
   - RCR calculation entry point.
3. `helper-scripts/calculate_rsi.py`
   - RSI calculation entry point.
4. `helper-scripts/calculate_frtc.py`
   - FRTC calculation entry point.
5. `config/requirements_rsi_words.json`
   - Versioned RSI vocabulary and review guidance.
6. `.github/workflows/requirements_metrics.yml`
   - Advisory automation workflow.

## Limitations
- RCR_TEMPLATE measures template content completeness, not semantic requirement completeness.
- RSI results are review candidates, not human-confirmed defects.
- FRTC measures recorded associations, not verified requirement satisfaction.
- Wiki link checks do not verify page existence or content.
- These versioned metrics do not overwrite the original historical baseline.

## Post-Merge Verification
- [ ] Verify API access and artifact upload on the IU self-hosted runner.
- [ ] Verify manual and event-based execution.
- [ ] Verify scheduled execution.
- [ ] Confirm that reports remain advisory and the job is not configured as a required merge check.

### Reviews

**stanmeye — CHANGES_REQUESTED (2026-10-29)**

The requirements metrics worked as expected during my manual testing, and the existing test suite passes. Requesting changes so the unit tests and fixtures you mentioned can be added to the PR. Once those are included, I'll pull the update and run them as part of the review.

**stanmeye — APPROVED (2026-10-29)**

Re-reviewed after the requested changes.  The added requirements metrics tests and fixtures address my previous concern. I ran the requirements metrics test suite locally (169/169 passed) and the full project test suite (226/226 passed). I also manually verified the RCR, RSI, and FRTC calculations during the initial review. All GitHub checks are passing as well.

Passed review. Approved.

### General Comments

**github-actions (2026-10-26)**

Code Coverage %: 93.87

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-74641)

**github-actions (2026-10-26)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-74642)

**github-actions (2026-10-26)**

Median Application Response Time: 7.754 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-74643)

**github-actions (2026-10-29)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-74958)

**github-actions (2026-10-29)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-74959)

**github-actions (2026-10-29)**

Pylint Score: 9.88/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-74960)

**github-actions (2026-10-29)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-74961)

**github-actions (2026-10-29)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-74962)

**github-actions (2026-10-29)**

Median Application Response Time: 7.660 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-74963)

**github-actions (2026-10-31)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75094)

**github-actions (2026-10-31)**

Pylint Score: 9.88/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75095)

**github-actions (2026-10-31)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75096)

**github-actions (2026-10-31)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75097)

**github-actions (2026-10-31)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75098)

**github-actions (2026-10-31)**

Median Application Response Time: 7.655 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75099)

**github-actions (2026-10-31)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75100)

**github-actions (2026-10-31)**

Median Application Response Time: 7.622 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75101)

**github-actions (2026-10-31)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75102)

**github-actions (2026-10-31)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75103)

**github-actions (2026-10-31)**

Pylint Score: 9.88/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75104)

**github-actions (2026-10-31)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75105)

**github-actions (2026-10-31)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75106)

**github-actions (2026-10-31)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75107)

**github-actions (2026-10-31)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75108)

**github-actions (2026-10-31)**

Median Application Response Time: 7.636 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75109)

**github-actions (2026-10-31)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75110)

**github-actions (2026-10-31)**

Pylint Score: 9.88/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/66#issuecomment-75111)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #70: Ignore response time report

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-10-26
- **Merged:** 2026-10-26
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/70

### Description

## Description
Adds `response-time-report.json` to `.gitignore` so the generated response time report is not shown as an untracked file when running the metric locally.

## Changes
- Added `response-time-report.json` to `.gitignore`.

## Verification
- Confirmed `response-time-report.json` no longer appears in `git status`.

Closes #69

### Reviews

**npnorman — APPROVED (2026-10-26)**

*No written review.*

### General Comments

**github-actions (2026-10-26)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/70#issuecomment-74700)

**github-actions (2026-10-26)**

Median Application Response Time: 7.506 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/70#issuecomment-74701)

**github-actions (2026-10-26)**

Code Coverage %: 93.87

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/70#issuecomment-74702)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #71: A user shall have spend and receive credits

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-10-27
- **Merged:** 2026-10-27
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/71

### Description

Closes #67 

# Features
This PR adds credits to the database as well as a system for automatic withdrawl and deposit of credits when a user buys or sells a book.

# Files
* `flaskr/__init__.py` adds functionality for verifying credits, adding credits, and removing credits
*  `flaskr/insert_fake_data.sql` is updated to insert preregistered users with default credits
* `flaskr/schema.sql` `credits` is added as a new field under the `User` table with a default value of `100`
* `tests/unit/test_purchase.py` Unit tests for all requirements have been added. As well, unit tests have been updated due to updated schema

# Tests
Tests can be run using `pytest tests/unit/test_purchase.py`
All tests expected to pass

### Reviews

**stanmeye — APPROVED (2026-10-27)**

Reviewed and tested locally.  The credit functionality is working as expected.

Verified:

- Purchase tests: 40/40 passed
- Full test suite: 75/75 passed
- Successful purchase correctly transfers credits from buyer to seller
- Insufficient funds correctly prevents the purchase without modifying credits or creating a purchase record
- New users correctly receive the default 100 credits
- Pylint: 9.88/10
- GitHub metric workflows passed

The implementation meets the requirements and is functioning correctly with the current codebase.

### General Comments

**github-actions (2026-10-27)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/71#issuecomment-74814)

**github-actions (2026-10-27)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/71#issuecomment-74816)

**github-actions (2026-10-27)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/71#issuecomment-74819)

**github-actions (2026-10-27)**

Median Application Response Time: 7.599 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/71#issuecomment-74820)

**github-actions (2026-10-27)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/71#issuecomment-74821)

**github-actions (2026-10-27)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/71#issuecomment-74822)

**github-actions (2026-10-27)**

Median Application Response Time: 7.592 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/71#issuecomment-74823)

**github-actions (2026-10-27)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/71#issuecomment-74824)

**github-actions (2026-10-27)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/71#issuecomment-74825)

**github-actions (2026-10-27)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/71#issuecomment-74826)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #72: Metrics

- **Author:** jtcochra
- **Status:** CLOSED
- **Created:** 2026-10-27
- **Merged:** N/A
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/72

### Description

accidentally deleted `metrics` branch, this is a up-to-date copy of the branch

### Reviews

*No reviews recorded.*

### General Comments

**github-actions (2026-10-27)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/72#issuecomment-74853)

**github-actions (2026-10-27)**

Median Application Response Time: 7.647 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/72#issuecomment-74854)

**github-actions (2026-10-27)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/72#issuecomment-74855)

**github-actions (2026-10-27)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/72#issuecomment-74856)

**github-actions (2026-10-27)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/72#issuecomment-74857)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #74: Add Automation for Pylint

- **Author:** jtcochra
- **Status:** MERGED
- **Created:** 2026-10-27
- **Merged:** 2026-10-27
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/74

### Description

Added `.github/workflows/pylint_automation.yml` for Pylint automation. Should run on pull requests involving Python source files.

### Reviews

**stanmeye — APPROVED (2026-10-27)**

Reviewed the Pylint automation and tested Pylint locally.  The current project score is 9.88/10, and score extraction was verified successfully.  The workflow is configured to run on pull requests containing Python source changes, store the numeric score in the shared metrics JSON, provide the full Pylint report in the Actions summary, and report the score on the PR. All existing automated checks passed.

The new workflow cannot be fully executed through GitHub Actions until it exists on the default branch, so an end-to-end workflow run should be verified after merge.  Passed review.

### General Comments

**github-actions (2026-10-27)**

Median Application Response Time: 7.640 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/74#issuecomment-74861)

**github-actions (2026-10-27)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/74#issuecomment-74862)

**github-actions (2026-10-27)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/74#issuecomment-74864)

**github-actions (2026-10-27)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/74#issuecomment-74866)

**github-actions (2026-10-27)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/74#issuecomment-74867)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #75: README.MD Updated with new Schema

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-10-27
- **Merged:** 2026-10-27
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/75

### Description

The schema was changed to allow for credits functionality, so the ER diagram must be updated to reflect the change.

### Reviews

**jtcochra — APPROVED (2026-10-27)**

Looks great!

### General Comments

**github-actions (2026-10-27)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/75#issuecomment-74877)

**github-actions (2026-10-27)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/75#issuecomment-74878)

**github-actions (2026-10-27)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/75#issuecomment-74879)

**github-actions (2026-10-27)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/75#issuecomment-74880)

**github-actions (2026-10-27)**

Median Application Response Time: 7.812 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/75#issuecomment-74881)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #76: Safety Automation

- **Author:** jtcochra
- **Status:** MERGED
- **Created:** 2026-10-27
- **Merged:** 2026-11-02
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/76

### Description

Added `.github/workflows/safety.yml`, which runs the Safety tool whenever we have a change to our dependencies (`requirements.txt`) on `main`. The result will be stored on the metrics branch, in `metrics/metrics.json`.

### Reviews

**leiqiu — APPROVED (2026-11-01)**

*No written review.*

### General Comments

**github-actions (2026-10-27)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/76#issuecomment-74882)

**github-actions (2026-10-27)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/76#issuecomment-74883)

**github-actions (2026-10-27)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/76#issuecomment-74884)

**github-actions (2026-10-27)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/76#issuecomment-74885)

**github-actions (2026-10-27)**

Median Application Response Time: 7.709 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/76#issuecomment-74886)

**github-actions (2026-11-01)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/76#issuecomment-75112)

**github-actions (2026-11-01)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/76#issuecomment-75113)

**github-actions (2026-11-01)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/76#issuecomment-75114)

**github-actions (2026-11-01)**

Median Application Response Time: 7.662 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/76#issuecomment-75115)

**github-actions (2026-11-01)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/76#issuecomment-75116)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #77: Code Churn Automation

- **Author:** jtcochra
- **Status:** MERGED
- **Created:** 2026-11-01
- **Merged:** 2026-11-04
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/77

### Description

**Requirement [#73](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/issues/73)**
# Features
This pull request adds automation for measuring code churn and storing the results.

# File Changes
Two files were added:
1. `.github/gitcodechurn.py`: This is the script itself which runs the code churn measurement
2. `.github/workflows/code-churn.yml`: This is the GitHub Actions automation file. The action is set to run each Monday at 6am and output the measurement into `metrics/metrics.json` file on the `metrics` branch.
# Tests
N/A

# Expected Results
N/A

### Reviews

**npnorman — APPROVED (2026-11-04)**

Looks good

### General Comments

**github-actions (2026-11-01)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/77#issuecomment-75117)

**github-actions (2026-11-01)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/77#issuecomment-75118)

**github-actions (2026-11-01)**

Pylint Score: 9.88/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/77#issuecomment-75119)

**github-actions (2026-11-01)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/77#issuecomment-75120)

**github-actions (2026-11-01)**

Median Application Response Time: 7.674 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/77#issuecomment-75121)

**github-actions (2026-11-01)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/77#issuecomment-75122)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #78: Fixed Rework Rate

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-11-02
- **Merged:** 2026-11-11
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/78

### Description

Rework Rate now looks at past 7 days.

### Reviews

**jtcochra — APPROVED (2026-11-11)**

*No written review.*

### General Comments

**github-actions (2026-11-02)**

Pylint Score: 9.88/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/78#issuecomment-75147)

**github-actions (2026-11-02)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/78#issuecomment-75148)

**github-actions (2026-11-02)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/78#issuecomment-75149)

**github-actions (2026-11-02)**

Median Application Response Time: 7.687 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/78#issuecomment-75150)

**github-actions (2026-11-02)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/78#issuecomment-75151)

**github-actions (2026-11-02)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/78#issuecomment-75152)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #80: Add username and password hash to User

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-11-03
- **Merged:** 2026-11-06
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80

### Description

## Summary

Adds username and password hash fields to the User table as the database foundation for registration and login.

## Changes

- Added unique, required `username` field to User
- Added required `password_hash` field to User
- Updated fake user data with usernames and hashed passwords
- Updated existing tests to create users with the new required fields
- Added a shared user test fixture
- Added unit tests for the new User schema and constraints

## Testing

- Verified fake user password hashes using Werkzeug
- Ran the full test suite successfully: **248 passed**

Closes #79

### Reviews

**npnorman — DISMISSED (2026-11-04)**

Please update the schema diagram on the README.md

**leiqiu — CHANGES_REQUESTED (2026-11-05)**

*No written review.*

**stanmeye — COMMENTED (2026-11-06)**

*No written review.*

**leiqiu — APPROVED (2026-11-06)**

*No written review.*

### General Comments

**github-actions (2026-11-03)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#issuecomment-75190)

**github-actions (2026-11-03)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#issuecomment-75191)

**github-actions (2026-11-03)**

Pylint Score: 9.88/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#issuecomment-75192)

**github-actions (2026-11-03)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#issuecomment-75193)

**github-actions (2026-11-03)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#issuecomment-75194)

**github-actions (2026-11-03)**

Median Application Response Time: 7.465 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#issuecomment-75195)

**github-actions (2026-11-06)**

Median Application Response Time: 7.671 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#issuecomment-75356)

**github-actions (2026-11-06)**

Code Coverage %: 93.91

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#issuecomment-75357)

**github-actions (2026-11-06)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#issuecomment-75358)

**github-actions (2026-11-06)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#issuecomment-75359)

**github-actions (2026-11-06)**

Average Cyclomatic Complexity: 2.89

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#issuecomment-75360)

**github-actions (2026-11-06)**

Pylint Score: 9.84/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#issuecomment-75361)

### Inline Code-Review Comments

**leiqiu (2026-11-05)**

- **File:** `flaskr/schema.sql`
- **Line:** 7

we should enforce the username length requirement from Issue #79
It specifies 1ΓÇô10 characters, but NOT NULL UNIQUE still allows an empty string and usernames longer than 10 characters. Please add a constraint such as CHECK(length(username) BETWEEN 1 AND 10) and boundary tests for lengths 0, 1, 10, and 11.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#discussion_r57578)

**stanmeye (2026-11-06)**

- **File:** `flaskr/schema.sql`
- **Line:** 7

Added a database constraint enforcing username length between 1-10 characters and added boundary tests for lengths 0, 1, 10 and 11.  All 252 tests still pass.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/80#discussion_r57588)

---

## PR #88: A user id and log in system shall replace current selection and access gates shall be implemented in the current pages

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-11-05
- **Merged:** 2026-11-05
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/88

### Description

Closes #81

# Features
* This feature adds an indicator at the top of the main page that shows "<username> is logged in" when a user is logged in.
* Users will be redirected from review, sell, and a purchase button if they are not logged in
* Tests and code updated to pass user ID by session instead of request arguments

# Files
* `flaskr/__init__.py` redirect checks have been added
* `flaskr/access_session.py` was created to standardize setting and getting a user's ID and login status
* `flaskr/templates/index.html` indicator based on login status was added
* `flaskr/templates/payment.html` User ID box along with outdated information was removed
* `flaskr/templates/review.html` User ID box removed
* `flaskr/templates/sell.html` Seller ID box removed
* `tests/robustness/test_eagle_robustness.py` tests updated with login before responses
* `tests/unit/test_index.py` login verification
* `tests/unit/test_purchase.py` Purchase page tests added for redirect and updated tests with login before responses
* `tests/unit/test_review.py` Review page tests added for redirect and updated tests with login before responses
* `tests/unit/test_sell.py` Sell page tests added for redirect and updated tests with login before responses
* `tests/utils.py` Adds standard login function for tests

# Tests
Expected results
* 252/252 pass

### Reviews

**stanmeye — APPROVED (2026-11-05)**

Reviewed the session-based user ID changes and access gates. Verified teh purchase flow still allows browsing while logged out and redirects to login when attempting to buy, and that Sell and Review redirect appropriately. All 252 tests pass locally. Approved.

### General Comments

**github-actions (2026-11-05)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/88#issuecomment-75287)

**github-actions (2026-11-05)**

Code Coverage %: 93.91

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/88#issuecomment-75288)

**github-actions (2026-11-05)**

Pylint Score: 9.84/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/88#issuecomment-75289)

**github-actions (2026-11-05)**

Average Cyclomatic Complexity: 2.89

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/88#issuecomment-75290)

**github-actions (2026-11-05)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/88#issuecomment-75291)

**github-actions (2026-11-05)**

Median Application Response Time: 7.487 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/88#issuecomment-75292)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #89: Update README.md

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-11-05
- **Merged:** 2026-11-06
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/89

### Description

## Summary

Updates the README database schema diagram to reflect the current database structure.

## Changes

- Added `username` and `password_hash` to the User entity
- Added `seller_id` to the Textbook entity
- Added the User-to-Textbook seller relationship to the schema diagram

This brings the README schema diagram up to date with the current application database.

### Reviews

**npnorman — APPROVED (2026-11-06)**

*No written review.*

### General Comments

**github-actions (2026-11-05)**

Median Application Response Time: 7.662 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/89#issuecomment-75318)

**github-actions (2026-11-05)**

Average Cyclomatic Complexity: 3.31

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/89#issuecomment-75319)

**github-actions (2026-11-05)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/89#issuecomment-75320)

**github-actions (2026-11-05)**

Code Coverage %: 94.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/89#issuecomment-75321)

**github-actions (2026-11-05)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/89#issuecomment-75322)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #92: Generate Metrics Dashboard

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-11-06
- **Merged:** 2026-11-07
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/92

### Description

Closes #91 

# Features
Adds the top 10 most recent values for the tracked metrics in metrics.json and displays them in the GitHub action step summary

# Files
* `.github/workflows/metrics_dashboard.yml` Holds the workflow information

# Tests
* All expected to pass

### Reviews

**leiqiu — APPROVED (2026-11-07)**

*No written review.*

### General Comments

**github-actions (2026-11-06)**

Median Application Response Time: 7.558 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/92#issuecomment-75372)

**github-actions (2026-11-06)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/92#issuecomment-75373)

**github-actions (2026-11-06)**

Average Cyclomatic Complexity: 2.89

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/92#issuecomment-75374)

**github-actions (2026-11-06)**

Code Coverage %: 93.91

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/92#issuecomment-75375)

**github-actions (2026-11-06)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/92#issuecomment-75376)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #93: Add user registration

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-11-07
- **Merged:** 2026-11-09
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/93

### Description

## Summary

Adds user registration functionality to the marketplace.

### Changes
- Added a registration page with username and password fields.
- Added validation requiring usernames to be between 1 and 10 characters.
- Added validation preventing duplicate usernames.
- Added validation preventing empty passwords.
- Passwords are hashed before being stored in the database.
- Added a successful registration page with a link back to the login page.
- Added unit tests covering registration, validation, password hashing, username boundaries, duplicate usernames, and the login link.

### Testing
- Added registration-specific unit tests.
- Full test suite passes: **270 passed**.

Closes #90

### Reviews

**jtcochra — APPROVED (2026-11-09)**

worked for me

### General Comments

**github-actions (2026-11-07)**

Average Cyclomatic Complexity: 3.05

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/93#issuecomment-75384)

**github-actions (2026-11-07)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/93#issuecomment-75385)

**github-actions (2026-11-07)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/93#issuecomment-75386)

**github-actions (2026-11-07)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/93#issuecomment-75387)

**github-actions (2026-11-07)**

Code Coverage %: 94.47

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/93#issuecomment-75388)

**github-actions (2026-11-07)**

Median Application Response Time: 7.850 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/93#issuecomment-75389)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #96: Login Functionality

- **Author:** jtcochra
- **Status:** MERGED
- **Created:** 2026-11-09
- **Merged:** 2026-11-12
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96

### Description

# Features
This PR adds login functionality for users on our website.

# File Changes
`flaskr/__init__.py`:
* imported functions to check password hash
* Added login functionality (take input, check whether user exists, if they do, modify the session to reflect that)

`flaskr/templates/login.html`: Simple login page. Direct copy of our registration page with some modification to reflect logging in instead of registering.

`tests/unit/test_login.py`: Added 4 tests for the login functionality.
* `test_login_page_response` makes sure the page can be accessed.
* `test_successful_login_sets_session_and_redirects` tests successful login attempt.
* `test_login_rejects_unknown_username` tests when user inputs unknown username (login fails)
* `test_login_rejects_incorrect_password` tests when user inputs unknown password (login fails)
You can run these tests with `pytest tests/unit/test_login.py`. On my Macbook, all 4 passed.

I also manually tested by re-initializing the db, registering a user, and then logging in. It worked.

# How To Run
You can check on your machine by running:
`git pull` (on main, to make sure you have most recent code)
`git checkout jtcochra-login-functionality`
`pytest tests/unit/test_login.py` (all should pass)

Then, you can check manually too:
`flask --app flaskr init-db` (initialize database)
`flask --app flaskr run` (initialize database)

Then you can register a user and try logging as them.

### Reviews

**stanmeye — CHANGES_REQUESTED (2026-11-10)**

Login authentication itself is working well, and all automated tests pass. I found an integration issue with the value stored in `user_id` that currently prevents authenticated users from successfully using Review, Sell, and Purchase after login. I also noted the missing registration link from our team requirements. Once those are addressed and the login test is updated for the correct user ID, I think this should be in good shape.

**npnorman — COMMENTED (2026-11-10)**

*No written review.*

**npnorman — COMMENTED (2026-11-10)**

*No written review.*

**npnorman — COMMENTED (2026-11-11)**

*No written review.*

**jtcochra — COMMENTED (2026-11-11)**

@stanmeye @npnorman 

Thanks for the comments.

`def login()` has been changed to use the `access_session.py` functions to set the user_id using their ID, not username.

A link to the register page has been added to the login page.

`test_successful_login_sets_session_and_redirects` has been changed to incorporate testing user ID instead of username.

**stanmeye — APPROVED (2026-11-12)**

Approved

### General Comments

**github-actions (2026-11-09)**

Median Application Response Time: 7.545 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75474)

**github-actions (2026-11-09)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75475)

**github-actions (2026-11-09)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75476)

**github-actions (2026-11-09)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75477)

**github-actions (2026-11-09)**

Code Coverage %: 94.71

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75499)

**github-actions (2026-11-09)**

Average Cyclomatic Complexity: 3.21

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75500)

**github-actions (2026-11-11)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75621)

**github-actions (2026-11-11)**

Median Application Response Time: 7.609 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75623)

**github-actions (2026-11-11)**

Code Coverage %: 94.71

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75627)

**github-actions (2026-11-11)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75628)

**github-actions (2026-11-11)**

Average Cyclomatic Complexity: 3.21

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75631)

**github-actions (2026-11-11)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75634)

**github-actions (2026-11-11)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75636)

**github-actions (2026-11-11)**

Median Application Response Time: 8.126 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75637)

**github-actions (2026-11-11)**

Code Coverage %: 95.59

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75639)

**github-actions (2026-11-11)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75641)

**github-actions (2026-11-11)**

Test Pass Rate %: 99.64

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75644)

**github-actions (2026-11-11)**

Average Cyclomatic Complexity: 

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75645)

**github-actions (2026-11-11)**

Average Cyclomatic Complexity: 3.21

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75647)

**github-actions (2026-11-11)**

Median Application Response Time: 8.062 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75649)

**github-actions (2026-11-11)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75652)

**github-actions (2026-11-11)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75654)

**github-actions (2026-11-11)**

Code Coverage %: 95.59

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75655)

**github-actions (2026-11-11)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#issuecomment-75656)

### Inline Code-Review Comments

**stanmeye (2026-11-10)**

- **File:** `flaskr/__init__.py`
- **Line:** 59

`user_id` should store the user's database ID rather than the username. The existing authenticated routes use this session value as `User.id`. During manual testing, logging in successfully as `user1` caused Review to return "User ID must be a number." and Sell/Purchase to return "Invalid User ID." Could we select the user's `id` along with `password_hash` during login and store that ID here instead? The successful-login test should  also be updated to verify the database ID rather than the username .

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#discussion_r57614)

**stanmeye (2026-11-10)**

- **File:** `flaskr/templates/login.html`
- **Line:** 28

Could we add a link to the registration page here? Our team requirements for the login page included a link for users who do not yet have an account to reach the existing `/register` page.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#discussion_r57615)

**npnorman (2026-11-10)**

- **File:** `flaskr/templates/login.html`
- **Line:** 28

I think something like "Not registered? Register here" can work

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#discussion_r57616)

**npnorman (2026-11-10)**

- **File:** `flaskr/__init__.py`
- **Line:** 59

I agree. You can just pull the user ID, but I dont think you need to change verifying the username, since they accomplish the same thing.

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#discussion_r57617)

**npnorman (2026-11-11)**

- **File:** `flaskr/__init__.py`
- **Line:** 59

Use the built in `set_is_logged_in` and `set_user_id` from `access_session.py`

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/96#discussion_r57699)

---

## PR #98: Implement logout functionality

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-11-12
- **Merged:** 2026-11-16
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98

### Description

## Summary

Implements logout functionality for authenticated users.

## Changes

- Added a /logout route.
- Clears the user's logged-in state and stored user ID using the existing session helper functions.
- Redirects the user to the homepage after logout.
- Displays a one-time "Logged out." confirmation message.
- Added automated tests for logout behavior and session state.
- Verified protected routes require authentication again after logout.

## Testing

- All 277 automated tests pass.
- Manually verified logout clears the authenticated session.
- Manually verified Sell and Review redirect to Login after logout.
- Manually verified textbooks remain browsable while logged out and authentication is required when attempting to complete a purchase.

Closes #97

### Reviews

**npnorman — APPROVED (2026-11-16)**

Looks good.

### General Comments

**github-actions (2026-11-12)**

Average Cyclomatic Complexity: 3.1

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-75887)

**github-actions (2026-11-12)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-75888)

**github-actions (2026-11-12)**

Median Application Response Time: 7.498 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-75889)

**github-actions (2026-11-12)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-75890)

**github-actions (2026-11-12)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-75891)

**github-actions (2026-11-12)**

Code Coverage %: 95.71

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-75892)

**github-actions (2026-11-12)**

Average Cyclomatic Complexity: 3.1

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-75911)

**github-actions (2026-11-12)**

Code Coverage %: 95.71

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-75912)

**github-actions (2026-11-12)**

Median Application Response Time: 7.519 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-75913)

**github-actions (2026-11-12)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-75914)

**github-actions (2026-11-12)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-75915)

**github-actions (2026-11-12)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-75916)

**github-actions (2026-11-16)**

Median Application Response Time: 7.693 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-76333)

**github-actions (2026-11-16)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-76334)

**github-actions (2026-11-16)**

Average Cyclomatic Complexity: 3.25

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-76336)

**github-actions (2026-11-16)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-76337)

**github-actions (2026-11-16)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-76338)

**github-actions (2026-11-16)**

Code Coverage %: 96.32

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/98#issuecomment-76339)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #100: Implement add credits functionality

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-11-12
- **Merged:** 2026-11-13
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/100

### Description

Closes #99

## Summary
- Added an Add Credits page for logged-in users.
- Added support for adding a positive credit amount with up to two decimal places.
- Added simulated Visa and Mastercard payment method selection.
- Updates and persists the logged-in user's credit balance.
- Displays a confirmation message and updated balance after a successful transaction.
- Redirects logged-out users to the login page.
- Added automated tests for authentication, valid credit additions, invalid amounts, and invalid payment methods.

## Testing
- 11 Add Credits tests passing.
- 285 total tests passing.
- Manually verified Visa and Mastercard credit additions.
- Manually verified logged-out users are redirected to login.

### Reviews

**jtcochra — APPROVED (2026-11-13)**

looks good

### General Comments

**github-actions (2026-11-12)**

Average Cyclomatic Complexity: 3.45

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/100#issuecomment-75905)

**github-actions (2026-11-12)**

Pylint Score: 9.84/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/100#issuecomment-75906)

**github-actions (2026-11-12)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/100#issuecomment-75907)

**github-actions (2026-11-12)**

Code Coverage %: 96.09

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/100#issuecomment-75908)

**github-actions (2026-11-12)**

Median Application Response Time: 7.591 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/100#issuecomment-75909)

**github-actions (2026-11-12)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/100#issuecomment-75910)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #101: A banner shall be displayed on all pages showing a home button page title loginusername and balance

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-11-13
- **Merged:** 2026-11-14
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/101

### Description

# Features
* Banner on each page that displays the home button, title, and either a login link or the current user's username and current balance

# Files
* `flaskr/__init__.py` Added `render_with_template` function to replace current `render_template` function to show banner on each page
* `flaskr/static/images/home_icon.png` image for login button
* `flaskr/static/styles/style.css` Added styling for banner elements
* All .html (execpt `macros.html`) Added banner as a macro
* `macros.html` added banner as a macro to be easily added to any page
* `utils.py` added to easily access the current username and credits from currently logged in user's user_id and to add `render_template_with_banner` function
* `tests/conftest.py` `create_user_and_login` fixture added for easy use in tests
* `tests/unit/test_banner.py` banner tests added
* `tests/unit/test_index.py` login message tests removed due to new req

# Tests
All tests expected to pass

### Reviews

**jtcochra — APPROVED (2026-11-14)**

Ran changes locally, functionality was as expected.
All tests passed.

Banner looks good!


### General Comments

**github-actions (2026-11-14)**

Code Coverage %: 96.25

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/101#issuecomment-76036)

**github-actions (2026-11-14)**

Median Application Response Time: 7.794 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/101#issuecomment-76037)

**github-actions (2026-11-14)**

Average Cyclomatic Complexity: 3.35

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/101#issuecomment-76038)

**github-actions (2026-11-14)**

Test Pass Rate %: 94.18

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/101#issuecomment-76039)

**github-actions (2026-11-14)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/101#issuecomment-76040)

**github-actions (2026-11-14)**

Pylint Score: 8.26/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/101#issuecomment-76041)

**github-actions (2026-11-14)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/101#issuecomment-76042)

**github-actions (2026-11-14)**

Median Application Response Time: 7.764 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/101#issuecomment-76043)

**github-actions (2026-11-14)**

Average Cyclomatic Complexity: 3.35

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/101#issuecomment-76044)

**github-actions (2026-11-14)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/101#issuecomment-76045)

**github-actions (2026-11-14)**

Code Coverage %: 96.25

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/101#issuecomment-76046)

**github-actions (2026-11-14)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/101#issuecomment-76047)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #102: Fix Code Churn Workflow

- **Author:** jtcochra
- **Status:** MERGED
- **Created:** 2026-11-14
- **Merged:** 2026-11-19
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102

### Description

This is a fix for the code churn workflow, which currently does not work.

# Summary
After running the workflow manually, I saw the error was raised at the `Append churn metric to metric JSON` step (line 55).
The error stated `Exception: Invalid arguments.`

# Problem
I reviewed `append_to_metrics_json.py` and saw its 4 required arguments:
```python
branch_name = sys.argv[1]
metric_category = sys.argv[2]
metric_name = sys.argv[3]
metric_value = sys.argv[4:]
```
My first version of `code-churn.yml` was missing the `metric_category` argument, as seen here:
```yml
- name: Append churn metric to metrics JSON
  run: |
    python3 ./helper-scripts/append_to_metrics_json.py \
      "${{ steps.source-branch.outputs.name }}" \
      Code-Churn \
      "${{ steps.churn.outputs.value }}"
```

# Proposed Change
I have modified `code-churn.yml` to also provide the `metric_category` argument, which in this case is "Design":
```yml
- name: Append churn metric to metrics JSON
  run: |
    python3 ./helper-scripts/append_to_metrics_json.py \
      "${{ steps.source-branch.outputs.name }}" \
      "Design"  \
      "Code-Churn" \
      "${{ steps.churn.outputs.value }}"
```


### Reviews

**leiqiu — COMMENTED (2026-11-15)**

*No written review.*

**jtcochra — COMMENTED (2026-11-17)**

*No written review.*

**npnorman — COMMENTED (2026-11-17)**

*No written review.*

**leiqiu — COMMENTED (2026-11-19)**

The Code Churn script compares changes across commits within the configured date range, so it needs the relevant commit history. The [run log](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/actions/runs/642162/job/1164178) shows fetch-depth: 1; I suggest setting it to 0 and rerunning the workflow to verify the calculation with the full commit history. Or perhaps, we don't need it at all?

**npnorman — APPROVED (2026-11-19)**

LGTM!

### General Comments

**github-actions (2026-11-14)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102#issuecomment-76063)

**github-actions (2026-11-14)**

Average Cyclomatic Complexity: 3.35

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102#issuecomment-76064)

**github-actions (2026-11-14)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102#issuecomment-76065)

**github-actions (2026-11-14)**

Median Application Response Time: 7.791 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102#issuecomment-76066)

**github-actions (2026-11-14)**

Code Coverage %: 96.25

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102#issuecomment-76067)

**github-actions (2026-11-18)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102#issuecomment-77437)

**github-actions (2026-11-18)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102#issuecomment-77438)

**github-actions (2026-11-18)**

Average Cyclomatic Complexity: 3.43

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102#issuecomment-77439)

**github-actions (2026-11-18)**

Median Application Response Time: 7.717 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102#issuecomment-77440)

**github-actions (2026-11-18)**

Code Coverage %: 96.37

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102#issuecomment-77442)

### Inline Code-Review Comments

**leiqiu (2026-11-15)**

- **File:** `.github/workflows/code-churn.yml`
- **Line:** 62

The current metrics.json on the metrics branch has no Design.Code-Churn entry, and the append helper silently skips missing keys. 

With the current file, the command exits successfully without writing a record. Could we initialize Design.Code-Churn before appending, or update the helper to create the entry if it's missing?

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102#discussion_r57745)

**jtcochra (2026-11-17)**

- **File:** `.github/workflows/code-churn.yml`
- **Line:** 62

Lei,

Thank you for the comments.

I don't believe it is necessary to initialize the entry before appending. As far as I can tell, my workflow follows the same structure as other successful workflows such as @npnorman 's `.github/workflows/code_coverage.yml`. However, I have limited experience with these mechanisms, so I could be wrong.

I would just think that if we needed to do what you suggested, then no other workflows would be working?

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102#discussion_r57790)

**npnorman (2026-11-17)**

- **File:** `.github/workflows/code-churn.yml`
- **Line:** 62

Added "Code-Churn" in metrics under "Design"

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/102#discussion_r57794)

---

## PR #106: Logged in Users Should Not Be Able to Access Login or Register Pages

- **Author:** jtcochra
- **Status:** MERGED
- **Created:** 2026-11-17
- **Merged:** 2026-11-18
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/106

### Description

**Feature**
Adding functionality to prevent users from accessing `login` or `register` pages while they are currently logged in.

**Changes**
* `flaskr/__init__.py`: Added logic checks beneath `login()` and `register()` to check if a user is logged in. If they are, they are redirected to the homepage and presented with the flash message.

* `tests/unit/test_auth_pages_when_logged_in.py`: Tests new functionality:
    * Visiting either the login or registration page sends them back to the home page and shows ΓÇ£Cannot login or register when logged in!ΓÇ¥
    * Submitting either pageΓÇÖs form does the same, so a POST canΓÇÖt bypass the redirect.

**Testing**
All tests pass.

### Reviews

**stanmeye — CHANGES_REQUESTED (2026-11-17)**

Reviewed and tested locally. Verified that logged-in users are redirected from both the login and registration pages, while logged-out users can still access both pages normally. The new authentication-page tests passed (4/4), and the full test suite passed with 299 tests and no failures.

Requesting adding docstrings to `test_logged_in_is_redirected_from_auth_pages()` and `test_logged_in_user_cannot_post_to_auth_pages()` for PEP-8 compliance, and then will approve.

**stanmeye — APPROVED (2026-11-18)**

Approved. Thanks for the changes.

### General Comments

**github-actions (2026-11-17)**

Average Cyclomatic Complexity: 3.33

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/106#issuecomment-76815)

**github-actions (2026-11-17)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/106#issuecomment-76816)

**github-actions (2026-11-17)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/106#issuecomment-76817)

**github-actions (2026-11-17)**

Code Coverage %: 96.39

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/106#issuecomment-76818)

**github-actions (2026-11-17)**

Median Application Response Time: 7.855 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/106#issuecomment-76819)

**github-actions (2026-11-17)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/106#issuecomment-76820)

**github-actions (2026-11-17)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/106#issuecomment-77107)

**github-actions (2026-11-18)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/106#issuecomment-77108)

**github-actions (2026-11-18)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/106#issuecomment-77109)

**github-actions (2026-11-18)**

Code Coverage %: 96.39

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/106#issuecomment-77110)

**github-actions (2026-11-18)**

Median Application Response Time: 7.856 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/106#issuecomment-77111)

**github-actions (2026-11-18)**

Average Cyclomatic Complexity: 3.33

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/106#issuecomment-77112)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #107: Prevent textbook listings with non-positive prices.

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-11-17
- **Merged:** 2026-11-19
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/107

### Description

Closes #104

## Summary
- Prevents textbooks from being listed for less than $0.01.
- Adds server-side validation to the Sell route for non-positive prices.
- Adds validation to `create_listing()` so invalid prices cannot be inserted into the database.
- Adds a minimum value of $0.01 to the Sell form.
- Adds automated tests for negative, zero, minimum-valid, and normal positive prices.
- Cleans up existing Sell test formatting and docstring consistency.

## Testing
- 9 Sell tests passing.
- 300 total tests passing with no failures.
- Manually verified that -$100.00 is rejected by the Sell form.
- Manually verified that $0.00 cannot be listed.
- Manually verified that $0.01 can be successfully listed.

### Reviews

**leiqiu — APPROVED (2026-11-19)**

*No written review.*

### General Comments

**github-actions (2026-11-17)**

Median Application Response Time: 7.621 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/107#issuecomment-76823)

**github-actions (2026-11-17)**

Code Coverage %: 96.37

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/107#issuecomment-76824)

**github-actions (2026-11-17)**

Average Cyclomatic Complexity: 3.33

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/107#issuecomment-76825)

**github-actions (2026-11-17)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/107#issuecomment-76826)

**github-actions (2026-11-17)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/107#issuecomment-76827)

**github-actions (2026-11-17)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/107#issuecomment-76828)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #108: Purchase page shall become home page and style shall be added

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-11-17
- **Merged:** 2026-11-18
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108

### Description

# Features

* Purchase and Home page are now one
* Review, sell, purchase on banner
* On review page, says "Your"
* Credits added to banner
* Title is a header
* Other headers moved down to lower level, e.g. h1 => h2
* removed mentioned of "Used Textbook Marketplace" except for banner

# Files

* `flaskr/__init__.py` index route changed
* `flaskr/static/styles/style.css` banner style changed
* `flaskr/templates/add-credits.html, flaskr/templates/login.html, flaskr/templates/payment.html, flaskr/templates/register.html, flaskr/templates/sell.html, flaskr/templates/successful-transaction.html` updated styling
* `flaskr/templates/index.html` removed
* `added lower banner section` flaskr/templates/macros.html
* `flaskr/templates/purchase.html` added messages to purchase page
* `flaskr/templates/review.html` changed wordage
* `tests/unit/test_review.py, tests/unit/test_registration.py` updated to match current wordage

# Tests

All tests expected to pass

### Reviews

**npnorman — COMMENTED (2026-11-17)**

*No written review.*

**jtcochra — APPROVED (2026-11-18)**

Reviewed code changes and ran the app locally. Looks good and fully functional.

### General Comments

**github-actions (2026-11-17)**

Code Coverage %: 96.3

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108#issuecomment-76829)

**github-actions (2026-11-17)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108#issuecomment-76830)

**github-actions (2026-11-17)**

Median Application Response Time: 7.820 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108#issuecomment-76831)

**github-actions (2026-11-17)**

Average Cyclomatic Complexity: 3.35

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108#issuecomment-76832)

**github-actions (2026-11-17)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108#issuecomment-76833)

**github-actions (2026-11-17)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108#issuecomment-76834)

**github-actions (2026-11-18)**

Code Coverage %: 96.37

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108#issuecomment-77120)

**github-actions (2026-11-18)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108#issuecomment-77121)

**github-actions (2026-11-18)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108#issuecomment-77122)

**github-actions (2026-11-18)**

Average Cyclomatic Complexity: 3.43

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108#issuecomment-77123)

**github-actions (2026-11-18)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108#issuecomment-77124)

**github-actions (2026-11-18)**

Median Application Response Time: 7.725 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108#issuecomment-77125)

### Inline Code-Review Comments

**npnorman (2026-11-17)**

- **File:** `flaskr/templates/macros.html`
- **Line:** 26

Needs to be updated to be centered vertically

[Original code-review comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/108#discussion_r57797)

---

## PR #109: Create general_metrics_flow.yml

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-11-19
- **Merged:** 2026-11-19
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/109

### Description

*No description provided.*

### Reviews

**jtcochra — APPROVED (2026-11-19)**

*No written review.*

### General Comments

**github-actions (2026-11-19)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/109#issuecomment-77850)

**github-actions (2026-11-19)**

Median Application Response Time: 7.637 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/109#issuecomment-77851)

**github-actions (2026-11-19)**

Average Cyclomatic Complexity: 3.52

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/109#issuecomment-77852)

**github-actions (2026-11-19)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/109#issuecomment-77853)

**github-actions (2026-11-19)**

Code Coverage %: 96.42

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/109#issuecomment-77854)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #110: DO NOT APPROVE

- **Author:** npnorman
- **Status:** CLOSED
- **Created:** 2026-11-19
- **Merged:** N/A
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110

### Description

*No description provided.*

### Reviews

*No reviews recorded.*

### General Comments

**github-actions (2026-11-19)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-77969)

**github-actions (2026-11-19)**

Average Cyclomatic Complexity: 3.52

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-77970)

**github-actions (2026-11-19)**

Median Application Response Time: 7.672 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-77972)

**github-actions (2026-11-19)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-77973)

**github-actions (2026-11-19)**

Metrics
Code Coverage: 96.42%

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-77974)

**github-actions (2026-11-19)**

Metrics
Code Coverage: 96.42%
Test Pass Rate: unavailable%

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-77977)

**github-actions (2026-11-19)**

Metrics
Code Coverage: 96.42%
Test Pass Rate: 100.0%

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-78027)

**github-actions (2026-11-19)**

# Metrics (On PR)

* Code Coverage: 96.42%
* Test Pass Rate: 100.0%
* Cyclomatic Complexity: 3.52

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-78041)

**github-actions (2026-11-19)**

| Metrics | Value |
|-|-|
| Code Coverage: | 96.42% |
| Test Pass Rate: | 100.0% |
| Cyclomatic Complexity: | 3.52 |

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-78051)

**github-actions (2026-11-19)**

| Metrics | Value |
|-|-|
| Code Coverage: | 96.42% |
| Test Pass Rate: | 100.0% |
| Cyclomatic Complexity: | 3.52 |
| Median Response Time: | 7.763ms |

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-78053)

**github-actions (2026-11-19)**

| Metrics | Value |
|-|-|
| Code Coverage: | 96.42% |
| Test Pass Rate: | 100.0% |
| Cyclomatic Complexity: | 3.52 |
| Median Response Time: | 7.854ms |
| Robustness Failure Rate | 0.0% |

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-78071)

**github-actions (2026-11-19)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-78077)

**github-actions (2026-11-19)**

| Metrics | Value |
|-|-|
| Code Coverage: | 96.42% |
| Test Pass Rate: | unavailable% |
| Cyclomatic Complexity: | 3.52 |
| Median Response Time: | 7.762ms |
| Robustness Failure Rate | 0.0% |
| Pylint Score | 9.86 |

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-78078)

**github-actions (2026-11-19)**

| Metrics | Value |
|-|-|
| Code Coverage: | 96.42% |
| Test Pass Rate: | 100.0% |
| Cyclomatic Complexity: | 3.52 |
| Median Response Time: | 7.709ms |
| Robustness Failure Rate | 0.0% |
| Pylint Score | 9.86 |

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-78079)

**github-actions (2026-11-19)**

| Metrics | Value |
|-|-|
| Code Coverage: | 96.42% |
| Test Pass Rate: | 100.0% |
| Cyclomatic Complexity: | 3.52 |
| Median Response Time: | 7.830ms |
| Robustness Failure Rate | 0.0% |
| Pylint Score | 9.86 |

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-78080)

**github-actions (2026-11-20)**

| Metrics | Value |
|-|-|
| Code Coverage | 96.42% |
| Test Pass Rate | 100.0% |
| Cyclomatic Complexity | 3.52 |
| Median Response Time | 7.748ms |
| Robustness Failure Rate | 0.0% |
| Pylint Score | 9.86 |

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-78081)

**github-actions (2026-11-20)**

| Metrics | Value |
|-|-|
| Code Coverage | 96.42% |
| Test Pass Rate | 100.0% |
| Cyclomatic Complexity | 3.52 |
| Median Response Time | unavailablems |
| Robustness Failure Rate | 0.0% |
| Pylint Score | unavailable |

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/110#issuecomment-78086)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #111: Generalize Metrics Into Common PR Workflow

- **Author:** npnorman
- **Status:** MERGED
- **Created:** 2026-11-20
- **Merged:** 2026-11-22
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/111

### Description

Features

* A new workflow organizes previous workflows and runs them on PR in a combined PR comment
* Composite actions help to simplify setup and metric appending

### Reviews

**jtcochra — APPROVED (2026-11-22)**

Looks good. Would make adding new metrics easier

### General Comments

**github-actions (2026-11-20)**

| Metrics | Value |
|-|-|
| Code Coverage | 96.42% |
| Test Pass Rate | 100.0% |
| Cyclomatic Complexity | 3.52 |
| Median Response Time | 7.667ms |
| Robustness Failure Rate | 0.0% |
| Pylint Score | 9.86 |

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/111#issuecomment-78087)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #114: Prevent sellers from buying their own textbooks

- **Author:** leiqiu
- **Status:** MERGED
- **Created:** 2026-11-21
- **Merged:** 2026-11-23
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/114

### Description

Closes #112 

## Summary

Signed-in sellers can still see their own textbook listings, with a gray, disabled **Buy this book** button. Other signed-in buyers can purchase those books, and guests who select **Buy this book** are directed to the login page.

The server rejects self-purchase at both payment and transaction submission before recording a purchase or transferring credits.

## Changes

- `flaskr/__init__.py` checks listing ownership when displaying books, opening payment, and completing a transaction.
- `flaskr/templates/purchase.html` disables the purchase button for the listing owner.
- `flaskr/static/styles/style.css` grays out disabled purchase buttons.
- `tests/unit/test_purchase.py` covers button states for guests and signed-in users, rejection of self-purchase, and successful purchases from other sellers. It also verifies that a rejected purchase leaves the book for sale and the seller's balance intact.

## Testing

- Purchase tests ΓÇö `python -m pytest -q tests/unit/test_purchase.py`
- Full suite ΓÇö `python -m pytest -q tests`
- Expected result ΓÇö all tests pass.

### Reviews

**stanmeye — APPROVED (2026-11-22)**

Reviewed and tested locally. Verified that sellers can still see their own textbook listings but cannot use the Buy button, while other users can still access the purchase flow normally. Also verified that manually bypassing the disabled button and navigating directly to the payment route for an owned textbook is rejected.

The purchase test suite passed with 45/45 tests, and the full test suite passed with 307 tests and no failures. The self-purchase tests also verify that rejected purchases do not create a purchase record, change credits, or remove the listing from sale.

Approved.

### General Comments

**github-actions (2026-11-21)**

Median Application Response Time: 8.988 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/114#issuecomment-78353)

**github-actions (2026-11-21)**

Code Coverage %: 96.19

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/114#issuecomment-78354)

**github-actions (2026-11-21)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/114#issuecomment-78355)

**github-actions (2026-11-21)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/114#issuecomment-78356)

**github-actions (2026-11-21)**

Average Cyclomatic Complexity: 3.7

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/114#issuecomment-78357)

**github-actions (2026-11-21)**

Pylint Score: 9.83/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/114#issuecomment-78358)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #115: Add password visibility toggle to login page

- **Author:** leiqiu
- **Status:** MERGED
- **Created:** 2026-11-21
- **Merged:** 2026-11-22
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/115

### Description

Closes #113 

## Summary

The login page masks the password by default. Users can select **Show password** to reveal it and **Hide password** to mask it again. Toggling preserves the entered password without submitting the form.

## Changes

- `flaskr/templates/login.html` adds a button next to the password input that switches the input type and updates the button label.
- `tests/unit/test_login.py` verifies that the password is masked by default and that **Show password** is a non-submit button.

## Testing

- Login tests ΓÇö `python -m pytest -q tests/unit/test_login.py` ΓÇö passed.
- Full suite ΓÇö `python -m pytest -q tests` ΓÇö passed.

### Reviews

**jtcochra — APPROVED (2026-11-22)**

Changes work as intended when ran locally. All tests passed.

### General Comments

**github-actions (2026-11-21)**

Median Application Response Time: 7.808 ms

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/115#issuecomment-78359)

**github-actions (2026-11-21)**

Average Cyclomatic Complexity: 3.52

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/115#issuecomment-78360)

**github-actions (2026-11-21)**

Pylint Score: 9.86/10

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/115#issuecomment-78361)

**github-actions (2026-11-21)**

Test Pass Rate %: 100.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/115#issuecomment-78362)

**github-actions (2026-11-21)**

Code Coverage %: 96.42

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/115#issuecomment-78363)

**github-actions (2026-11-21)**

Robustness Failure Rate: 0.0

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/115#issuecomment-78364)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #117: Removed unnecessary complexity within create_app.sell

- **Author:** stanmeye
- **Status:** MERGED
- **Created:** 2026-11-23
- **Merged:** 2026-11-24
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/117

### Description

## Summary

Removes a redundant POST request-method check from the Sell route. Since GET requests already return before reaching the textbook listing logic, the additional POST conditional was unnecessary.

This simplifies the route without changing its existing authentication, validation, or listing behavior.

## Testing

- Sell tests: 9/9 passed
- Full test suite: 307/307 passed
- Cyclomatic complexity of `create_app.sell` reduced from C (11) to B (10)

Closes #116

### Reviews

**jtcochra — APPROVED (2026-11-24)**

Looks good.

### General Comments

**github-actions (2026-11-23)**

| Metrics | Value |
|-|-|
| Code Coverage | 96.18% |
| Test Pass Rate | 100.0% |
| Cyclomatic Complexity | 3.65 |
| Median Response Time | 8.767ms |
| Robustness Failure Rate | 0.0% |
| Pylint Score | 9.87 |

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/117#issuecomment-78630)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---

## PR #118: Changed Title of Purchase Page

- **Author:** jtcochra
- **Status:** MERGED
- **Created:** 2026-11-24
- **Merged:** 2026-11-24
- **Original PR:** https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/118

### Description

Simple fix to change the browser tab title from "Purchase" to "Used Textbook Marketplace" on the homepage.

### Reviews

**stanmeye — APPROVED (2026-11-24)**

Reviewed and tested locally. Verified that the homepage browser tab title now displays "Used Textbook Marketplace" as intended. The full test suite also passed with 307 tests and no failures.

Approved.

### General Comments

**github-actions (2026-11-24)**

| Metrics | Value |
|-|-|
| Code Coverage | 96.19% |
| Test Pass Rate | 100.0% |
| Cyclomatic Complexity | 3.7 |
| Median Response Time | 8.885ms |
| Robustness Failure Rate | 0.0% |
| Pylint Score | 9.83 |

[Original comment](https://github.iu.edu/Eagle-10/565-Marketplace-Eagle10/pull/118#issuecomment-78635)

### Inline Code-Review Comments

*No inline code-review comments recorded.*

---
