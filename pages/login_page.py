from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.products_page import ProductsPage


class LoginPage(BasePage):

    USERNAME = By.ID, "user-name"
    PASSWORD = By.ID, "password"
    LOGIN_BUTTON = By.ID, "login-button"


    def open_page(self):
        self.driver.get("https://www.saucedemo.com/")
        return self

    def login(self, username, password):
        self.input(self.USERNAME, username)
        self.input(self.PASSWORD, password)
        self.click(self.LOGIN_BUTTON)
        return ProductsPage(self.driver)

    def is_loaded(self):
        return super().is_loaded(self.LOGIN_BUTTON)
