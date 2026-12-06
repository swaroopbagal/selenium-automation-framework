import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.read_data import read_login_data

@pytest.mark.parametrize("case", read_login_data())
def test_login_data_driven(driver, app_url, case):
    login = LoginPage(driver)
    login.open(app_url)
    login.login(case["username"], case["password"])

    if case["expected"] == "success":
        assert InventoryPage(driver).title() == "Products"
    elif case["expected"] == "locked":
        assert "locked out" in login.error_message().lower()
    else:
        assert "do not match" in login.error_message().lower()
