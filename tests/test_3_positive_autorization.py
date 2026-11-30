import allure
import pytest
from selenium.webdriver.common.by import By

from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет успешную авторизацию")
@allure.description("Проверят открытие страницы товаров при успешной авторизвции")
def test_positive_autorization(driver):
    username = "standard_user"
    password = "secret_sauce"
    login_page = LoginPage(driver)
    login_page.open_page().login(username, password)

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Get products page",
        attachment_type=allure.attachment_type.PNG
    )
    logo = driver.find_element(By.CSS_SELECTOR, ".app_logo")
    assert logo.text == "Swag Labs"