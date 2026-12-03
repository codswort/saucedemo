import allure
import pytest

from models.user import User
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет удаление товара из корзины")
@allure.description("Добавляет товар в корзину, потом удаляет, проверяет, что корзина пуста")
def test_delete_product_in_cart(driver):
    product_name = "Sauce Labs Bolt T-Shirt"
    user = User("standard_user", "secret_sauce")
    cart_page = (
        LoginPage(driver)
        .open_page()
        .login_success(user.username, user.password)
        .add_to_cart(product_name)
        .go_to_cart()
        .wait_until_opened()
    )
    cart_page.delete_item(product_name)

    cart_page.attach_screenshot("Корзина после удаления")

    assert cart_page.is_empty()
