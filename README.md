# Selenium Automation Framework

A maintainable UI automation framework built with **Python, Selenium WebDriver and Pytest** using the Page Object Model (POM).

## Features
- Page Object Model with reusable page actions
- Data-driven login tests using CSV (CSV files can be opened and edited in Excel)
- Explicit waits and reusable driver setup
- Automatic screenshot capture when a test fails
- Logging and HTML test reports
- GitHub Actions workflow for automated execution

## Application under test
This learning project uses the public SauceDemo practice application: https://www.saucedemo.com/

Public demo credentials only:
- Standard user: `standard_user`
- Password: `secret_sauce`
- Locked user: `locked_out_user`

## Setup
Python 3.10+ and Google Chrome are recommended.

```bash
git clone https://github.com/swaroopbagal/selenium-automation-framework.git
cd selenium-automation-framework
python -m venv venv
# Windows: venv\\Scripts\\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
```

Selenium Manager manages the compatible browser driver in supported environments.

## Run tests
```bash
pytest
pytest tests/test_login_data_driven.py -v
pytest --html=reports/report.html --self-contained-html
```

Failed-test screenshots are saved under `screenshots/`; logs are written to `logs/test_execution.log`.

## Project structure
- `config/` framework configuration
- `data/` CSV test data
- `pages/` Page Object classes
- `tests/` automated test cases
- `utils/` driver, logging and screenshot utilities
- `.github/workflows/` CI workflow

## Notes
This is a portfolio/learning project targeting a third-party demo website, so selectors or behavior may change. The tests have been committed but must be run locally or through the Actions tab to confirm the current result. No real customer data is used.
