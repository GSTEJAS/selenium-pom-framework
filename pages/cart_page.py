from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    REMOVE_BUTTON_PREFIX = "remove-"
    CART_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")

    def get_item_count(self):
        return len(self.driver.find_elements(*self.CART_ITEM))

    def get_item_names(self):
        elements = self.driver.find_elements(*self.CART_ITEM_NAMES)
        return [e.text for e in elements]

    def remove_item(self, product_id):
        locator = (By.ID, f"{self.REMOVE_BUTTON_PREFIX}{product_id}")
        self.click(locator)

    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)
