import allure
import pytest

from models.CustomerInfo import CustomerInfo
from models.user import User
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("E2E: полный цикл покупки")
@allure.description(
    "Авторизация, добавление товара в корзину, оформление заказа, проверка суммы, завершение заказа"
)
def test_e2e_checkout(driver):
    product_name = "Sauce Labs Bolt T-Shirt"
    product_price = "$15.99"
    customer = CustomerInfo(first_name="Ильназ", last_name="Набиев", postal_code="345")

    login_page = LoginPage(driver)
    user = User("standard_user", "secret_sauce")
    products_page = login_page.open_page().login_success(user.username, user.password)
    assert products_page.get_logo_text() == "Swag Labs"

    cart_page = (
        products_page
        .add_to_cart(product_name)
        .go_to_cart()
        .wait_until_opened()
    )
    assert product_name in cart_page.get_products()
    assert cart_page.get_price(product_name) == product_price

    checkout_page = cart_page.go_to_checkout().wait_until_opened_one()
    checkout_page.fill_info(customer)
    checkout_page.wait_until_opened_two()

    assert product_name in checkout_page.get_products()
    assert checkout_page.get_price(product_name) == product_price

    sum_without_tax = checkout_page.get_sum_without_tax()
    tax = checkout_page.get_tax_amount()
    total = checkout_page.get_total_price()
    assert round(sum_without_tax + tax, 2) == total

    finish_page = checkout_page.go_to_finish().wait_until_opened()

    finish_page.attach_screenshot("Заказ завершён")
    assert finish_page.get_complete_message() == "Thank you for your order!"
