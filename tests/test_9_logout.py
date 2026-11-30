import allure
import pytest
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет успешный выход из аккаунта")
@allure.description("Тест проводит авторизацию потом выходит из аккаунта, и проверяет, что выход успешен")
def test_logout(driver):
    username = "standard_user"
    password = "secret_sauce"
    login_page = LoginPage(driver)
    products_page = login_page.open_page().login(username, password)
    products_page.logout()

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Get products page",
        attachment_type=allure.attachment_type.PNG
    )
    assert driver.current_url == "https://www.saucedemo.com/"