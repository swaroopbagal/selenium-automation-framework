import pytest
from config.settings import BASE_URL
from utils.driver_factory import create_driver
from utils.screenshot import save_screenshot
from utils.logger import get_logger

logger = get_logger()

@pytest.fixture
def driver():
    browser = create_driver()
    yield browser
    browser.quit()

@pytest.fixture
def app_url():
    return BASE_URL

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        browser = item.funcargs.get("driver")
        if browser:
            try:
                path = save_screenshot(browser, item.name)
                logger.error("Test failed: %s | Screenshot: %s", item.name, path)
            except Exception as error:
                logger.exception("Could not capture failure screenshot: %s", error)
