import allure
import pytest

from models.user import User
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет успешную авторизацию")
@allure.description("Проверят открытие страницы товаров при успешной авторизации")
def test_positive_autorization(driver):
    user = User("standard_user", "secret_sauce")
    product_page = (
        LoginPage(driver)
        .open_page()
        .login_success(user.username, user.password)
    )

    product_page.attach_screenshot("Страница товаров")

    assert product_page.get_logo_text() == "Swag Labs"
