import allure
import pytest
from selenium.webdriver.common.by import By

from models.user import User
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет успешную авторизацию")
@allure.description("Проверят открытие страницы товаров при успешной авторизации")
def test_positive_autorization(driver):
    login_page = LoginPage(driver)
    user = User("standard_user", "secret_sauce")
    login_page.open_page().login(user.username, user.password)

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Страница товаров",
        attachment_type=allure.attachment_type.PNG
    )
    logo = driver.find_element(By.CSS_SELECTOR, ".app_logo")
    assert logo.text == "Swag Labs"
