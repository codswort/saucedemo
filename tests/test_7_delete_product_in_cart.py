import allure
import pytest
from selenium.webdriver.common.by import By

from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет удаление товара из корзины")
@allure.description("Добавляет товар в корзину, потом удаляет, проверяет, что корзина пуста")
def test_delete_product_in_cart(driver):
    product_name = "Sauce Labs Bolt T-Shirt"
    login = "standard_user"
    password = "secret_sauce"
    login_page = LoginPage(driver)
    cart_page = (
        login_page
        .open_page()
        .login(login, password)
        .add_to_cart(product_name)
        .go_to_cart()
        .wait_until_opened()
    )
    cart_page.delete_item(product_name)

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Get products prices",
        attachment_type=allure.attachment_type.PNG
    )

    assert len(driver.find_elements(By.CSS_SELECTOR, ".cart_item")) == 0