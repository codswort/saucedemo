import allure
import pytest

from models.user import User
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет успешный выход из аккаунта")
@allure.description("Тест проводит авторизацию потом выходит из аккаунта, и проверяет, что выход успешен")
def test_logout(driver):
    user = User("standard_user", "secret_sauce")
    products_page = (
        LoginPage(driver)
        .open_page()
        .login_success(user.username, user.password)
    )
    products_page.logout()
    login_page = LoginPage(driver).wait_until_opened()

    login_page.attach_screenshot("Страница после выхода из системы")
    assert login_page.is_loaded()
