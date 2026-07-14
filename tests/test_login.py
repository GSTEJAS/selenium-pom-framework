import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from tests.test_data import STANDARD_USER, LOCKED_OUT_USER, INVALID_USER


class TestLogin:

    def test_valid_login_redirects_to_products_page(self, driver):
        login_page = LoginPage(driver).load()
        login_page.login(STANDARD_USER["username"], STANDARD_USER["password"])

        products_page = ProductsPage(driver)
        assert products_page.is_loaded(), "Products page did not load after valid login"
        assert "inventory.html" in products_page.get_current_url()

    def test_locked_out_user_sees_error(self, driver):
        login_page = LoginPage(driver).load()
        login_page.login(LOCKED_OUT_USER["username"], LOCKED_OUT_USER["password"])

        assert login_page.has_error()
        assert "locked out" in login_page.get_error_message().lower()

    def test_invalid_credentials_show_error(self, driver):
        login_page = LoginPage(driver).load()
        login_page.login(INVALID_USER["username"], INVALID_USER["password"])

        assert login_page.has_error()
        assert "do not match" in login_page.get_error_message().lower()

    def test_empty_username_shows_error(self, driver):
        login_page = LoginPage(driver).load()
        login_page.login("", STANDARD_USER["password"])

        assert login_page.has_error()
        assert "username is required" in login_page.get_error_message().lower()

    def test_empty_password_shows_error(self, driver):
        login_page = LoginPage(driver).load()
        login_page.login(STANDARD_USER["username"], "")

        assert login_page.has_error()
        assert "password is required" in login_page.get_error_message().lower()
