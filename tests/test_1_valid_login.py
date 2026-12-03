import allure
import pytest

from models.user import User
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет страницу авторизации (введен логин)")
@allure.description("Проверят вывод ошибки при вводе валидного логина, если пароль не введен")
def test_valid_login(driver):
    user = User("standard_user", "")
    login_page = (
        LoginPage(driver)
        .open_page().
        login_failure(user.username, user.password)
    )

    login_page.attach_screenshot("Ошибка: пароль не введен")
    assert login_page.get_error_message() == "Epic sadface: Password is required"
