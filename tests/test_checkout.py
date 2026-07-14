from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutInfoPage, CheckoutOverviewPage, CheckoutCompletePage
from tests.test_data import STANDARD_USER, SAMPLE_PRODUCT_ID


class TestCheckout:

    def _add_item_and_go_to_checkout(self, driver):
        login_page = LoginPage(driver).load()
        login_page.login(STANDARD_USER["username"], STANDARD_USER["password"])

        products_page = ProductsPage(driver)
        products_page.add_to_cart_by_product_id(SAMPLE_PRODUCT_ID)
        products_page.go_to_cart()

        cart_page = CartPage(driver)
        cart_page.checkout()

    def test_complete_purchase_end_to_end(self, driver):
        """Full happy-path flow: login -> add to cart -> checkout ->
        fill info -> review totals -> finish -> confirmation."""
        self._add_item_and_go_to_checkout(driver)

        info_page = CheckoutInfoPage(driver)
        info_page.fill_info("Tejas", "GS", "560001")
        info_page.continue_to_overview()

        overview_page = CheckoutOverviewPage(driver)
        item_total = overview_page.get_item_total()
        tax = overview_page.get_tax()
        total = overview_page.get_total()

        # Business rule check: total must equal item total + tax
        assert round(item_total + tax, 2) == round(total, 2), (
            f"Total mismatch: {item_total} + {tax} != {total}"
        )

        overview_page.finish()

        complete_page = CheckoutCompletePage(driver)
        assert complete_page.is_order_complete()
        assert "Thank you" in complete_page.get_confirmation_message()

    def test_checkout_requires_first_name(self, driver):
        self._add_item_and_go_to_checkout(driver)

        info_page = CheckoutInfoPage(driver)
        info_page.fill_info("", "GS", "560001")
        info_page.continue_to_overview()

        assert "First Name is required" in info_page.get_error_message()

    def test_checkout_requires_postal_code(self, driver):
        self._add_item_and_go_to_checkout(driver)

        info_page = CheckoutInfoPage(driver)
        info_page.fill_info("Tejas", "GS", "")
        info_page.continue_to_overview()

        assert "Postal Code is required" in info_page.get_error_message()
