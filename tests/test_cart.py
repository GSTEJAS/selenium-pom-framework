from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from tests.test_data import STANDARD_USER, SAMPLE_PRODUCT_ID, SAMPLE_PRODUCT_ID_2


class TestCart:

    def _login(self, driver):
        login_page = LoginPage(driver).load()
        login_page.login(STANDARD_USER["username"], STANDARD_USER["password"])
        return ProductsPage(driver)

    def test_add_single_item_updates_cart_badge(self, driver):
        products_page = self._login(driver)
        products_page.add_to_cart_by_product_id(SAMPLE_PRODUCT_ID)

        assert products_page.get_cart_count() == 1

    def test_add_multiple_items_updates_cart_badge(self, driver):
        products_page = self._login(driver)
        products_page.add_to_cart_by_product_id(SAMPLE_PRODUCT_ID)
        products_page.add_to_cart_by_product_id(SAMPLE_PRODUCT_ID_2)

        assert products_page.get_cart_count() == 2

    def test_cart_page_lists_added_items(self, driver):
        products_page = self._login(driver)
        products_page.add_to_cart_by_product_id(SAMPLE_PRODUCT_ID)
        products_page.go_to_cart()

        cart_page = CartPage(driver)
        assert cart_page.get_item_count() == 1
        assert "Sauce Labs Backpack" in cart_page.get_item_names()

    def test_remove_item_from_cart(self, driver):
        products_page = self._login(driver)
        products_page.add_to_cart_by_product_id(SAMPLE_PRODUCT_ID)
        products_page.go_to_cart()

        cart_page = CartPage(driver)
        cart_page.remove_item(SAMPLE_PRODUCT_ID)

        assert cart_page.get_item_count() == 0

    def test_sort_products_price_low_to_high(self, driver):
        products_page = self._login(driver)
        products_page.sort_by("lohi")

        prices = products_page.get_all_prices()
        assert prices == sorted(prices), "Products are not sorted low to high"
