import allure
import pytest
from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет удаление товара из корзины")
@allure.description("Добавляет товар в корзину, потом удаляет, проверяет, что корзина пуста")
def test_delete_product_in_cart(driver):
    product_name = "Sauce Labs Bolt T-Shirt"
    login_page = LoginPage(driver)
    cart_page = (
        login_page
        .open_page()
        .login("standard_user", "secret_sauce")
        .add_to_cart(product_name)
        .go_to_cart()
        .wait_until_opened()
    )
    cart_page.delete_item(product_name)

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Корзина после удаления",
        attachment_type=allure.attachment_type.PNG
    )

    assert cart_page.is_empty()