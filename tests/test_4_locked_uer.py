import allure
import pytest
from selenium.webdriver.common.by import By

from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет авторизацию заблокированного пользователя")
@allure.description("Проверят вывод ошибки при попытке авторизации заблокированного пользователя")
def test_locked_user(driver):
    login = "locked_out_user"
    password = "secret_sauce"
    login_page = LoginPage(driver)
    login_page.open_page().login(login, password)

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Get error_text_locked_user",
        attachment_type=allure.attachment_type.PNG
    )
    error_text = driver.find_element(By.CSS_SELECTOR, ".error-message-container")
    assert error_text.text == "Epic sadface: Sorry, this user has been locked out."