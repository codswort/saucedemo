import allure
import pytest
from selenium.webdriver.common.by import By

from models.user import User
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет успешный выход из аккаунта")
@allure.description("Тест проводит авторизацию потом выходит из аккаунта, и проверяет, что выход успешен")
def test_logout(driver):
    login_page = LoginPage(driver)
    user = User("standard_user", "secret_sauce")
    products_page = login_page.open_page().login(user.username, user.password)
    products_page.logout()

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Страница после выхода из системы",
        attachment_type=allure.attachment_type.PNG
    )
    assert driver.current_url == "https://www.saucedemo.com/"
    assert driver.find_element(By.ID, "login-button").is_displayed()