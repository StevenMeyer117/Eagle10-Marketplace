# Eagle 10 Internal Documentation
This document outlines the guidelines for the Eagle 10 software development team. The guidelines presented here are able to be modified by the team with approval from team members. Suggested changes to the guidelines can be proposed through pull request.

# Programming Style
## Python
Please use the style guide introduced in [PEP 8](https://peps.python.org/pep-0008/), written by Guido van Rossum.

## SQL
Please we use the [*SQL Style Guide*](https://www.sqlstyle.guide/) by Simon Holywell.

## HTML/CSS
TODO

# Pull Request Checklist
Following a procedure will make pull requests straightforward for both the contributor and the reviewer.

## For Contributors
1. Create a distinct branch for your pull request using the following naming convention: `<username>-<feature-name>`
2. Describe the feature(s) you are adding.
3. For each file you have added or made changes in, describe and list the changes you have added or made.
4. List the tests you have added and how to run them.
5. Report the expected test results. Whether the tests should pass or fail.
6. Please perform a cursory check to make sure no unintentional changes are being requested.

## For Reviewers
1. Review comments and source code to gain understanding of requested changes.
3. Does the code meet the requirements of the feature being added?
4. Checkout the associated branch on your local machine. First ensure your repo is up to date:
```bash
git checkout main
git pull
git checkout <branch-name>
```
5. Manually test the proposed features.
6. Report any failing tests and request changes.
7. Run metric tools locally and check any GitHub workflows to ensure quality standards are met.
8. Review code and notify the contributor if you see:
    * Unused code (including libraries, imports)
    * Leftover comments
    * Code that does not adhere to our style conventions
9. If no revisions are required, leave a comment signifying a passed review and approve the pull request. 
10. **Do not merge the pull request yourself.** Send a notification to the contributor and let them merge the pull request themselves.
