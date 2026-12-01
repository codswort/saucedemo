import allure
import pytest

from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет страницу авторизации (введен пароль)")
@allure.description("Проверят вывод ошибки при вводе валидного пароля, если логин не введен")
def test_valid_password(driver):
    password = "secret_sauce"
    login_page = LoginPage(driver)
    login_page.open_page().login("", password)

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Ошибка: логин не введен",
        attachment_type=allure.attachment_type.PNG
    )
    assert login_page.get_error_message() == "Epic sadface: Username is required"