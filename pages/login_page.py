import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.products_page import ProductsPage

BASE_URL = "https://www.saucedemo.com/"

class LoginPage(BasePage):

    USERNAME = By.ID, "user-name"
    PASSWORD = By.ID, "password"
    LOGIN_BUTTON = By.ID, "login-button"
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message-container")

    @allure.step("Открытие страницы логина")
    def open_page(self):
        self.driver.get(BASE_URL)
        return self

    @allure.step("Авторизация: user={username}")
    def login(self, username, password):
        self.input(self.USERNAME, username)
        self.input(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
        return ProductsPage(self.driver)

    def is_loaded(self):
        return super().is_loaded(self.LOGIN_BUTTON)

    @allure.step("Получение текста ошибки")
    def get_error_message(self):
        return self.driver.find_element(*self.ERROR_MESSAGE).text

