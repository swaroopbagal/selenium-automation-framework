from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_add_backpack_to_cart(driver, app_url):
    login = LoginPage(driver)
    login.open(app_url)
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    assert inventory.title() == "Products"
    inventory.add_backpack_to_cart()
    assert inventory.cart_count() == "1"
    inventory.open_cart()
    assert CartPage(driver).item_name() == "Sauce Labs Backpack"
