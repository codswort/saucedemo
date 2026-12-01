import allure
import pytest

from models.user import User
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет авторизацию заблокированного пользователя")
@allure.description("Проверят вывод ошибки при попытке авторизации заблокированного пользователя")
def test_locked_user(driver):
    login_page = LoginPage(driver)
    user = User("locked_out_user", "secret_sauce")
    login_page.open_page().login(user.username, user.password)

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Ошибка: пользователь заблокирован",
        attachment_type=allure.attachment_type.PNG
    )

    assert login_page.get_error_message() == "Epic sadface: Sorry, this user has been locked out."
