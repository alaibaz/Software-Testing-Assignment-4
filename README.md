# Software Testing – Assignment 4
**Build a CI/CD pipeline for automated testing**

| Student detail | Information |
|---|---|
| Name | Alaiba |
| Student ID | F26BSE055 |
| University | Salim Habib University |
| Degree | BS Software Engineering |
| Semester | 5th |
| Course | Software Testing |
| Assignment | 4 |

## 1. Objective and tools
This project tests the SauceDemo online shop before release and publishes the HTML test report to GitHub Pages only after the complete test suite passes on a push to `main`.

- Application: https://www.saucedemo.com/
- Language: Python 3.12
- Browser automation: Selenium WebDriver
- Test runner: Pytest
- Reporting: pytest-html
- CI/CD: GitHub Actions
- Report website: GitHub Pages
- Design: Page Object Model (POM), with one fresh browser session per test.

## 2. Setup and run locally
Requirements: Python 3.10+ and Google Chrome. Selenium Manager can obtain a compatible driver when internet access is available.

```bash
python -m venv .venv
```
Windows PowerShell:
```powershell
.venv\\Scripts\\Activate.ps1
```
macOS/Linux:
```bash
source .venv/bin/activate
```
Install pinned dependencies:
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```
Run the Assignment 4 suite:
```bash
pytest tests/test_assignment4.py --html=reports/report.html --self-contained-html
```
Run headlessly:
```powershell
$env:HEADLESS="1"; pytest tests/test_assignment4.py --html=reports/report.html --self-contained-html
```
To use Microsoft Edge locally, set `BROWSER=edge` (and optionally `HEADLESS=1`) before running pytest. The workflow uses headless Chrome.

The complete assignment suite is 15 separately runnable Pytest functions. Run an individual case with, for example:
```bash
pytest tests/test_assignment4.py::test_TC01_valid_login_displays_inventory
```

## 3. Fifteen-case test plan
Every test begins from a fresh browser session at the logged-out SauceDemo login page. Inputs below are demo credentials, product selections or fictional checkout details. Selenium explicit waits are used for observable page elements and state.

| ID | Starting state | Inputs | Steps | Expected result |
|---|---|---|---|---|
| TC01 | Logged out | standard_user / secret_sauce | Sign in | Inventory page and Products title are visible |
| TC02 | Logged out | standard_user / incorrect_password | Submit login | Error appears; login page and form remain visible |
| TC03 | Logged out | Sauce Labs Backpack | Sign in, add product, open cart | Named product appears with quantity one |
| TC04 | Logged out | Sauce Labs Backpack | Add product, open cart, remove it | Product disappears and cart is empty |
| TC05 | Logged out | Backpack; blank first name | Open checkout and submit incomplete customer details | Required-field validation appears; checkout cannot advance |
| TC06 | Logged out | Backpack; Alaiba / Student / 75000 | Complete checkout and finish order | Order confirmation appears |
| TC07 | Logged out | locked_out_user / secret_sauce | Attempt login | Locked-account error appears and login form remains visible |
| TC08 | Logged out | standard_user / secret_sauce | Sign in, open menu, log out | Login form reappears |
| TC09 | Logged out | Sauce Labs Backpack | Sign in, open named product | Detail page name and price match inventory listing |
| TC10 | Logged out | Price (low to high) | Sign in and sort inventory | All six displayed prices are in ascending numeric order |
| TC11 | Logged out | Name (Z to A) | Sign in and sort inventory | All six product names are in descending alphabetical order |
| TC12 | Logged out | Backpack and Bike Light | Sign in, add both, open cart | Badge shows two and both names appear in cart |
| TC13 | Logged out | Sauce Labs Backpack | Add item, open cart, Continue Shopping, return to cart | Inventory reopens and selected item remains in cart |
| TC14 | Logged out | Backpack and Bike Light; fictional customer details | Add both, proceed to checkout overview | Subtotal equals item-price sum; total equals subtotal plus tax |
| TC15 | Logged out | Sauce Labs Backpack | Open checkout information and cancel | Cart reopens with selected product still present |

At least two negative cases are included: invalid-password login (TC02), missing checkout information (TC05), and locked-out account (TC07). TC06 supplies the complete end-to-end purchase journey.

## 4. CI/CD behaviour
Workflow: `.github/workflows/ci-cd.yml`.

- Pull requests targeting `main`: check out the proposed commit, install Python/dependencies/Chrome, and run all 15 tests headlessly. No deployment job runs for a pull request.
- Pushes to `main`: run the same test job. The report and screenshots are uploaded as a downloadable workflow artifact even if tests fail.
- Deployment: the `deploy` job has `needs: test`, and its condition permits deployment only for a successful push to `main`. It publishes the HTML report and an index page containing the exact tested commit SHA and workflow run link.
- A failed assertion makes Pytest return a non-zero exit code, so the test job fails and the dependent deployment is skipped. The previously published Pages site is not overwritten by that failed run.

## 5. Evidence and required pipeline enforcement demonstration
These evidence items must be generated by running the workflow in the student's own GitHub repository. They are intentionally not fabricated in this local project.

1. Push the correct project to `main`. Wait for the workflow to pass. Save the successful workflow URL, deployed report URL and baseline commit SHA.
2. Create a temporary branch from the passing main commit and open a pull request targeting `main`. Save the pull-request workflow URL.
3. After merging the passing baseline, temporarily change one assertion in `tests/test_assignment4.py` to an incorrect expected value (for example, change the TC01 expected page title from `Products` to `Wrong Products`). Commit and push this deliberately failing change directly to `main` for the controlled assignment demonstration.
4. Confirm the test job fails at the changed assertion and the deploy job is skipped. Download and retain the failed run's HTML report and diagnostic evidence from its artifact.
5. Open the published GitHub Pages URL and verify it still displays the baseline commit SHA and baseline report. Capture a screenshot.
6. Restore the original correct assertion in a new commit and push to `main`. Confirm the tests pass, deployment succeeds, and the website now displays the restored commit SHA.
7. Add the real URLs and commit SHAs below, then capture screenshots of the relevant GitHub Actions runs and report website.

### Evidence record – complete after actual GitHub runs

| Evidence | URL / commit SHA |
|---|---|
| Repository URL | **ADD YOUR REPOSITORY URL** |
| GitHub Pages report URL | **ADD YOUR PUBLISHED REPORT URL** |
| Pull-request run URL | **ADD ACTUAL PR WORKFLOW URL** |
| Passing baseline run URL | **ADD ACTUAL BASELINE RUN URL** |
| Baseline commit SHA | **ADD ACTUAL BASELINE SHA** |
| Deliberately failed main run URL | **ADD ACTUAL FAILED RUN URL** |
| Failed commit SHA | **ADD ACTUAL FAILED SHA** |
| Restored passing run URL | **ADD ACTUAL RESTORED RUN URL** |
| Restored commit SHA | **ADD ACTUAL RESTORED SHA** |

### Required 2–3 sentence explanation for the submission
During the controlled failure demonstration, the deliberately incorrect expected value in TC01 caused its assertion to fail, so Pytest returned a non-zero exit code and the CI test job failed. Because the deployment job depends on the successful test job, GitHub Actions skipped deployment, leaving the previously published baseline report and its commit ID online until the corrected commit passed.

## 6. Reports and failure diagnostics
- Local HTML report: `reports/report.html` (generated by the test command).
- GitHub Actions artifact: `test-report-and-diagnostics-<run number>` (uploaded with `if: always()` for passing and failing runs).
- Failed-test screenshots: `screenshots/` and attached to the HTML report where supported.
- The report is not committed as a static file; it is generated from the actual run to avoid presenting stale or invented results.

## 7. GitHub Pages one-time configuration
In the GitHub repository, open **Settings → Pages → Build and deployment → Source**, select **GitHub Actions**, and save. The workflow requires repository Actions permissions and Pages deployment permissions. Push the project to the `main` branch after this configuration.

## 8. Repository structure
```text
Assignment04_SauceDemo/
├── .github/workflows/ci-cd.yml
├── pages/                    # Page Object Model classes
├── tests/
│   ├── test_assignment4.py   # All 15 required independent tests
│   └── ...                   # Earlier Assignment 03 tests retained
├── reports/                  # Generated HTML report
├── screenshots/              # Failure screenshots
├── conftest.py               # Fresh browser fixture and screenshot hook
├── requirements.txt          # Pinned dependencies
├── pytest.ini
└── README.md
```

## 9. Student submission checklist
- [x] Tool selection and demo shop
- [x] Fifteen independent Assignment 4 test functions
- [x] Test plan records ID, starting state, inputs, steps and expected result
- [x] Fresh browser session per test
- [x] Observable Selenium waits
- [x] Local full-suite command and pinned dependencies
- [x] Pull-request and main-push workflow triggers
- [x] Headless CI browser execution
- [x] HTML report artifact for passing and failing runs
- [x] Failure screenshot/diagnostic capture
- [x] Deployment depends on successful test job and only runs on main push
- [x] Report site includes tested commit ID
- [ ] Execute and record baseline GitHub run, commit and report URL
- [ ] Execute and record deliberate failed-main run and prove deployment skipped
- [ ] Capture screenshot showing baseline report remains online after failure
- [ ] Restore assertion and record passing run, commit and updated report
- [ ] Add actual repository, Pages, PR and workflow URLs
