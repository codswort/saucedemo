import allure
import pytest
from selenium.webdriver.common.by import By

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
    first_name, second_name, postal_code = "Ильназ", "Набиев", "345"

    login_page = LoginPage(driver)
    user = User("standard_user", "secret_sauce")
    products_page = login_page.open_page().login(user.username, user.password)
    assert products_page.is_loaded((By.CSS_SELECTOR, ".app_logo"))

    cart_page = (
        products_page
        .add_to_cart(product_name)
        .go_to_cart()
        .wait_until_opened()
    )
    assert product_name in cart_page.get_products()
    assert cart_page.get_price(product_name) == product_price

    checkout_page = cart_page.go_to_checkout().wait_until_opened_one()
    checkout_page.fill_info(first_name, second_name, postal_code)
    checkout_page.wait_until_opened_two()

    assert product_name in checkout_page.get_products()
    assert checkout_page.get_price(product_name) == product_price

    sum_without_tax = checkout_page.get_sum_without_tax()
    tax = checkout_page.get_tax_amount()
    total = checkout_page.get_total_price()
    assert round(sum_without_tax + tax, 2) == total

    finish_page = checkout_page.go_to_finish().wait_until_opened()

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Заказ завершён",
        attachment_type=allure.attachment_type.PNG,
    )
    assert finish_page.get_complete_message() == "Thank you for your order!"
