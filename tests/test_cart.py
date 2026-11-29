import pytest
from pages.login_page import LoginPage


@pytest.mark.basic
def test_order(driver):
    product_name = "Sauce Labs Bolt T-Shirt"
    product_price = "$15.99"
    login_page = LoginPage(driver)

    cart_page = (
        login_page
        .open_page()
        .login("standard_user", "secret_sauce")
        .add_to_cart(product_name)
        .go_to_cart()
        .wait_until_opened()
    )

    products = cart_page.get_products()
    assert product_name in products
    assert cart_page.get_price(product_name) == product_price