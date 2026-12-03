import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.products_page import ProductsPage

BASE_URL = "https://www.saucedemo.com/"

class LoginPage(BasePage):

    USERNAME = By.ID, "user-name"
    PASSWORD = By.ID, "password"
    LOGIN_BUTTON = By.ID, "login-button"
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message-container")

    @allure.step("Ожидание открытия страницы логина")
    def wait_until_opened(self):
        self.wait.until(EC.visibility_of_element_located(self.LOGIN_BUTTON))
        return self

    @allure.step("Открытие страницы логина")
    def open_page(self):
        self.driver.get(BASE_URL)
        return self

    @allure.step("Успешная авторизация: user={username}")
    def login_success(self, username, password):
        self.input(self.USERNAME, username)
        self.input(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

        if self.is_error_present():
            raise ValueError(self.get_error_message())
        return ProductsPage(self.driver)

    @allure.step("Неуспешная авторизация: user={username}")
    def login_failure(self, username, password):
        self.input(self.USERNAME, username)
        self.input(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

        if not self.is_error_present():
            raise ValueError(self.get_error_message())
        return self

    def is_loaded(self):
        return super().is_loaded(self.LOGIN_BUTTON)

    @allure.step("Получение текста ошибки")
    def get_error_message(self):
        return self.driver.find_element(*self.ERROR_MESSAGE).text

    def is_error_present(self):
        return bool(self.driver.find_elements(*self.ERROR_MESSAGE))

    def get_base_url(self):
        return BASE_URL

    def get_login_button(self):
        return self.driver.find_element(*self.LOGIN_BUTTON)
