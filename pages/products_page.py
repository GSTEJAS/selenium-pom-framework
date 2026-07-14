from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductsPage(BasePage):
    URL_PATH = "inventory.html"

    PAGE_TITLE = (By.CLASS_NAME, "title")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    INVENTORY_ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    INVENTORY_ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")

    def add_to_cart_by_product_id(self, product_id):
        """product_id example: 'sauce-labs-backpack' ->
        button id becomes 'add-to-cart-sauce-labs-backpack'"""
        locator = (By.ID, f"add-to-cart-{product_id}")
        self.click(locator)

    def get_cart_count(self):
        if self.is_visible(self.CART_BADGE, timeout=2):
            return int(self.get_text(self.CART_BADGE))
        return 0

    def go_to_cart(self):
        self.click(self.CART_ICON)

    def is_loaded(self):
        return self.is_visible(self.PAGE_TITLE, timeout=5)

    def sort_by(self, option_value):
        """option_value: 'lohi', 'hilo', 'az', 'za'"""
        from selenium.webdriver.support.ui import Select
        dropdown = self.find(self.SORT_DROPDOWN)
        Select(dropdown).select_by_value(option_value)

    def get_all_prices(self):
        elements = self.driver.find_elements(*self.INVENTORY_ITEM_PRICES)
        return [float(e.text.replace("$", "")) for e in elements]
