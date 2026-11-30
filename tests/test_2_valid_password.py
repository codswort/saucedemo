import allure
import pytest
from selenium.webdriver.common.by import By

from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет страницу авторизации (введен пароль)")
@allure.description("Проверят вывод ошибки при вводе валидного пароля, если логин не введен")
def test_valid_login(driver):
    password = "secret_sauce"
    login_page = LoginPage(driver)
    login_page.open_page().login("", password)

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Get error_text_password",
        attachment_type=allure.attachment_type.PNG
    )
    error_text = driver.find_element(By.CSS_SELECTOR, ".error-message-container")
    assert error_text.text == "Epic sadface: Username is required"