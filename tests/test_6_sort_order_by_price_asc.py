import allure
import pytest

from pages.login_page import LoginPage


@pytest.mark.basic
@allure.title("Проверяет сортировку товаров по возрастанию цены")
@allure.description("Проверят товаров по цене, начиная с маньшей стоимости")
def test_sort_products_acs(driver):
    login = "standard_user"
    password = "secret_sauce"
    login_page = LoginPage(driver)
    product_page = login_page.open_page().login(login, password)
    product_page.sort_by(2)
    prices = product_page.get_product_prices()

    allure.attach(
        driver.get_screenshot_as_png(),
        name="Get products prices",
        attachment_type=allure.attachment_type.PNG
    )

    assert prices == sorted(prices)