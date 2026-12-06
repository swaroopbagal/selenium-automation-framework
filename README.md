# Selenium Automation Framework | Python + PyTest

A reusable browser automation framework designed around **Page Object Model (POM)**. It brings test data, page interactions, browser setup and reporting utilities into a structured project layout.

<p>
<img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white" alt="Python"/>
<img src="https://img.shields.io/badge/Selenium-43B02A?logo=selenium" alt="Selenium"/>
<img src="https://img.shields.io/badge/PyTest-0A9EDC" alt="PyTest"/>
<img src="https://img.shields.io/badge/Framework-POM-6C5CE7" alt="POM"/>
</p>

## Framework capabilities

- Page Object Model for separation of test logic and page actions
- Data-driven login testing using CSV test data
- Shared browser setup and teardown
- Explicit waits for synchronisation
- Screenshot capture on test failure (as implemented in the test hooks)
- Logging and HTML report support
- GitHub Actions workflow configuration

## Application under test

Public SauceDemo practice application: https://www.saucedemo.com/

Demo accounts:
- Standard user: `standard_user`
- Password: `secret_sauce`
- Locked user: `locked_out_user`

Use only the public demo application and synthetic data.

## Technology stack

| Technology | Responsibility |
|---|---|
| Python 3.10+ | Automation language |
| Selenium WebDriver | Browser control |
| PyTest | Test runner and fixtures |
| CSV | Data-driven test input |
| Logging | Execution diagnostics |
| pytest-html | HTML reporting, where configured |
| GitHub Actions | CI workflow |

## Project structure

- `config/` – framework configuration
- `data/` – CSV test data
- `pages/` – Page Object classes
- `tests/` – automated test cases
- `utils/` – browser, logging and screenshot helpers
- `.github/workflows/` – workflow configuration

## Setup

```bash
git clone https://github.com/swaroopbagal/selenium-automation-framework.git
cd selenium-automation-framework
python -m venv venv
```

Activate the environment:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

Install project dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run tests

```bash
pytest -v
pytest tests/test_login_data_driven.py -v
```

If the report plugin is installed and the reports directory exists:

```bash
pytest --html=reports/report.html --self-contained-html
```

## What a reviewer can inspect

1. How page objects encapsulate browser interactions.
2. How test data is separated from test logic.
3. How fixtures manage the browser lifecycle.
4. How waits reduce timing-related flakiness.
5. How logs and failure screenshots support debugging.

## Project status

This is a learning and portfolio framework tested against a public demo website. Website changes, browser versions and environment configuration can affect results. Run the current suite or review the latest CI run before reporting execution outcomes.

## Author

**Swaroop Bagal** · MCA Graduate · C-DAC Certified  
[GitHub](https://github.com/swaroopbagal) · [LinkedIn](https://www.linkedin.com/in/swaroop-bagal/) · [Email](mailto:swaroopbagal06@gmail.com)
