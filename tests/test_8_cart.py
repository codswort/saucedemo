import allure
import pytest

from models.user import User
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет товара в корзине")
@allure.description("Проводит авторизацию, отправляет товар в корзину и сравнивает название товара и цену в корзине")
def test_order(driver):
    product_name = "Sauce Labs Bolt T-Shirt"
    product_price = "$15.99"
    login_page = LoginPage(driver)
    user = User("standard_user", "secret_sauce")
    cart_page = (
        login_page
        .open_page()
        .login(user.username, user.password)
        .add_to_cart(product_name)
        .go_to_cart()
        .wait_until_opened()
    )

    products = cart_page.get_products()
    allure.attach(
        driver.get_screenshot_as_png(),
        name="Товары в корзине",
        attachment_type=allure.attachment_type.PNG
    )
    assert product_name in products
    assert cart_page.get_price(product_name) == product_price