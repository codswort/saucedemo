import allure
import pytest

from models.user import User
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет страницу авторизации (введен пароль)")
@allure.description("Проверят вывод ошибки при вводе валидного пароля, если логин не введен")
def test_valid_password(driver):
    user = User("", "secret_sauce")
    login_page =(
        LoginPage(driver)
        .open_page()
        .login_failure(user.username, user.password)
    )

    login_page.attach_screenshot("Ошибка: логин не введен")
    assert login_page.get_error_message() == "Epic sadface: Username is required"
