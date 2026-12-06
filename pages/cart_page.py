from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT = (By.ID, "checkout")

    def item_name(self):
        return self.text_of(self.ITEM_NAME)

    def checkout(self):
        self.click(self.CHECKOUT)
