import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class FinishPage(BasePage):
    COMPLETE_MESSAGE = By.CSS_SELECTOR, ".complete-header"


    @allure.step("Ожидание открытия последней страницы")
    def wait_until_opened(self):
        self.wait.until(EC.url_contains("/checkout-complete.html"))
        return self

    @allure.step("Получение сообщения поздравления с покупкой")
    def get_complete_message(self):
        return self.driver.find_element(*self.COMPLETE_MESSAGE).text