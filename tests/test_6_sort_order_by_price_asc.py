import allure
import pytest

from models.user import User
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет сортировку товаров по возрастанию цены")
@allure.description("Проверят товаров по цене, начиная с маньшей стоимости")
def test_sort_products_as(driver):
    user = User("standard_user", "secret_sauce")
    product_page = (
        LoginPage(driver)
        .open_page()
        .login_success(user.username, user.password)
    )
    product_page.sort_by(2)
    prices = product_page.get_product_prices()

    product_page.attach_screenshot("Цены после сортировки")

    assert prices == sorted(prices)
