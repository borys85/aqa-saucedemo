import pytest
import allure
from selenium import webdriver
from selenium.webdriver.edge.options import Options as EdgeOptions
from pages.login_page import LoginPage


@allure.feature("Login Functionality")
@allure.story("User Authentication")
class TestLogin:

    @pytest.fixture(scope="class")
    def setup(self):
        options = EdgeOptions()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--window-size=1920,1080')
        driver = webdriver.Edge(options=options)
        yield driver
        driver.quit()

    @pytest.fixture(autouse=True)
    def login_page(self, setup):
        return LoginPage(setup).open()

    @allure.title("Успешный логин стандартного пользователя")
    def test_successful_login(self, login_page):
        login_page.login("standard_user", "secret_sauce")
        assert login_page.is_login_successful()

    @allure.title("Логин с неверным паролем")
    def test_login_with_invalid_password(self, login_page):
        login_page.login("standard_user", "wrong_password")
        assert login_page.is_error_message_displayed()

    @allure.title("Логин заблокированного пользователя")
    def test_login_locked_out_user(self, login_page):
        login_page.login("locked_out_user", "secret_sauce")
        assert login_page.is_error_message_displayed()

    @allure.title("Логин с пустыми полями")
    def test_login_with_empty_fields(self, login_page):
        login_page.login("", "")
        assert login_page.is_error_message_displayed()

    @allure.title("Логин пользователя с задержками")
    def test_login_performance_glitch_user(self, login_page):
        login_page.login("performance_glitch_user", "secret_sauce")
        assert login_page.is_login_successful()