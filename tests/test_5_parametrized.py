import allure
import pytest
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет негативные кейсы при авторизации")
@allure.description("Проверяет вывод ошибок при попытке авторизации с неверными кредами")
@pytest.mark.parametrize("username, password, expected_error", [
    ("standard_user", "wrong_pass", "Username and password do not match"),
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "", "Password is required"),
])
def test_negative_creds(driver, username, password, expected_error):
    login_page = (
        LoginPage(driver)
        .open_page()
        .login_failure(username, password)
    )

    login_page.attach_screenshot("Ошибка авторизации")
    assert expected_error in login_page.get_error_message()