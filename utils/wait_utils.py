from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class WaitUtils:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_for_element(self, locator, timeout=10):
        """Ожидание появления элемента"""
        WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def wait_for_element_clickable(self, locator, timeout=10):
        """Ожидание кликабельности элемента"""
        WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_url_to_contain(self, substring, timeout=10):
        """Ожидание, пока URL содержит подстроку"""
        WebDriverWait(self.driver, timeout).until(
            EC.url_contains(substring)
        )

    def wait_for_page_load(self, timeout=10):
        """Ожидание полной загрузки страницы"""
        WebDriverWait(self.driver, timeout).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )

    def wait_with_timeout(self, seconds):
        """Простое ожидание (для задержек)"""
        time.sleep(seconds)