from selenium.webdriver.common.by import By
from .base_page import BasePage
import time


class LoginPage(BasePage):
    # Locators
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    PRODUCT_TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    
    # URLs
    BASE_URL = "https://www.saucedemo.com/"
    INVENTORY_URL = "https://www.saucedemo.com/inventory.html"
    
    # Error messages
    ERROR_INVALID_CREDENTIALS = "Epic sadface: Username and password do not match any user in this service"
    ERROR_LOCKED_USER = "Epic sadface: Sorry, this user has been locked out."
    ERROR_EMPTY_FIELDS = "Epic sadface: Username is required"

    def __init__(self, driver):
        super().__init__(driver)
        self.driver.get(self.BASE_URL)

    def open(self):
        """Открыть страницу логина"""
        self.driver.get(self.BASE_URL)
        return self

    def login(self, username, password):
        """Выполнить логин с заданными учетными данными"""
        self.enter_text(self.USERNAME_INPUT, username)
        self.enter_text(self.PASSWORD_INPUT, password)
        self.click_element(self.LOGIN_BUTTON)

    def get_error_message(self):
        """Получить текст ошибки"""
        return self.find_element(self.ERROR_MESSAGE).text

    def is_error_message_displayed(self):
        """Проверить отображение ошибки"""
        return self.is_element_visible(self.ERROR_MESSAGE)

    def is_login_successful(self):
        """Проверить успешный логин"""
        return self.get_current_url() == self.INVENTORY_URL and \
               self.is_element_visible(self.PRODUCT_TITLE)

    def get_product_title_text(self):
        """Получить текст заголовка продуктов"""
        return self.find_element(self.PRODUCT_TITLE).text