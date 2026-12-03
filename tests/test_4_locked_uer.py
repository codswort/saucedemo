import allure
import pytest

from models.user import User
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет авторизацию заблокированного пользователя")
@allure.description("Проверят вывод ошибки при попытке авторизации заблокированного пользователя")
def test_locked_user(driver):
    user = User("locked_out_user", "secret_sauce")
    login_page = (
        LoginPage(driver)
        .open_page()
        .login_failure(user.username, user.password)
    )

    login_page.attach_screenshot("Ошибка: пользователь заблокирован")

    assert login_page.get_error_message() == "Epic sadface: Sorry, this user has been locked out."
