import allure
import pytest
from selenium.webdriver.common.by import By

from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет негативные кецсы при авторизации")
@allure.description("Проверят вывод ошибок при попытке авторизации с неверными кредами")
@pytest.mark.parametrize("username, password, expected_error", [
    ("standard_user", "wrong_pass", "Username and password do not match"),
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "", "Password is required"),
])
def test_negative_creds(driver, username, password, expected_error):
    login_page = LoginPage(driver)
    login_page.open_page().login(username, password)

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Get error_text_negative_creds",
        attachment_type=allure.attachment_type.PNG
    )
    assert expected_error in login_page.get_error_message()