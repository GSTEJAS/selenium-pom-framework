# Selenium Test Automation Framework — Page Object Model

An end-to-end UI test automation framework built with **Python + Selenium
WebDriver**, structured on the **Page Object Model (POM)**, targeting
[Sauce Demo](https://www.saucedemo.com) as the application under test.

## Why this project

Sauce Demo is a purpose-built practice site for QA automation. This
framework automates the core user journey — **login → browse/sort
products → cart management → checkout → order confirmation** — covering
both positive and negative scenarios, the way a real regression suite
would.

## Project structure

```
selenium-pom-framework/
├── pages/                  # Page Objects — one class per page/screen
│   ├── base_page.py        # Shared wait/click/type helpers
│   ├── login_page.py
│   ├── products_page.py
│   ├── cart_page.py
│   └── checkout_page.py    # Info, Overview, Complete steps
├── tests/
│   ├── conftest.py         # Pytest fixtures (WebDriver setup/teardown)
│   ├── test_data.py        # Centralized test accounts & product IDs
│   ├── test_login.py       # 5 login scenarios (valid, locked, invalid, empty fields)
│   ├── test_cart.py        # Add/remove items, cart badge, sorting
│   └── test_checkout.py    # Full purchase flow + validation errors
├── reports/                 # HTML test reports + failure screenshots
├── pytest.ini
└── requirements.txt
```

## Design decisions (worth mentioning in interviews)

- **Page Object Model**: test logic never touches locators directly —
  every page interaction goes through a page class. If Sauce Demo's
  HTML changes, only one file needs updating.
- **Explicit waits, not `time.sleep()`**: `BasePage` wraps
  `WebDriverWait` + `expected_conditions` so tests aren't flaky and
  aren't slowed down by fixed sleeps.
- **Function-scoped `driver` fixture**: every test gets a clean browser
  session, so no test can leak state (e.g. a full cart) into the next
  one.
- **Failure screenshots**: if a test fails, a screenshot is
  automatically saved to `reports/` — the first thing you'd want when
  triaging a red build.
- **Negative test coverage**: locked-out users, invalid credentials,
  empty required fields — not just the happy path.

## Setup

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Requires Google Chrome installed locally. `webdriver-manager` downloads
the matching ChromeDriver automatically — no manual driver setup.

## Running the tests

```bash
# Run everything, headless (default), generates reports/report.html
pytest

# Run one file
pytest tests/test_login.py

# Run with a visible browser (useful while debugging)
pytest --headless=False
```

Open `reports/report.html` in a browser afterward for a full pass/fail
breakdown.

## Test coverage summary

| Suite | Scenarios |
|---|---|
| Login | valid login, locked-out user, invalid credentials, empty username, empty password |
| Cart | add single/multiple items, cart badge count, cart listing, remove item, price sort |
| Checkout | full purchase (with total = subtotal + tax check), missing first name, missing postal code |

## Possible extensions

- Parameterize login tests across all Sauce Demo user types (`problem_user`, `performance_glitch_user`) using `pytest.mark.parametrize`
- Add cross-browser runs (Chrome + Firefox) via a `--browser` CLI flag
- Wire into GitHub Actions for CI on every push
