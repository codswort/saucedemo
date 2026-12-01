import allure
import pytest

from models.user import User
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет страницу авторизации (введен логин)")
@allure.description("Проверят вывод ошибки при вводе валидного логина, если пароль не введен")
def test_valid_login(driver):
    login_page = LoginPage(driver)
    user = User("standard_user", "")
    login_page.open_page().login(user.username, user.password)

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Ошибка: пароль не введен",
        attachment_type=allure.attachment_type.PNG
    )
    assert login_page.get_error_message() == "Epic sadface: Password is required"
