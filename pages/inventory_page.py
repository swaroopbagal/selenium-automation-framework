from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def title(self):
        return self.text_of(self.TITLE)

    def add_backpack_to_cart(self):
        self.click(self.ADD_BACKPACK)

    def cart_count(self):
        return self.text_of(self.CART_BADGE)

    def open_cart(self):
        self.click(self.CART_LINK)
