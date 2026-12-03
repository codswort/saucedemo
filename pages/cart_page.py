import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):

    CART_ITEM = By.CSS_SELECTOR, ".cart_item"
    ITEM_NAME = By.CSS_SELECTOR, "[data-test='inventory-item-name']"
    ITEM_PRICE = By.CSS_SELECTOR, "[data-test='inventory-item-price']"
    DELETE_BUTTON = By.CSS_SELECTOR, ".cart_button"
    CHECKOUT_BUTTON = By.CSS_SELECTOR, "[id='checkout']"


    @allure.step("Ожидание открытия корзины")
    def wait_until_opened(self):
       self.wait.until(EC.url_contains("/cart.html"))
       return self

    @allure.step("Получение списка товаров в корзине")
    def get_products(self):
        items = self.driver.find_elements(*self.CART_ITEM)
        products = []
        for item in items:
            name = item.find_element(*self.ITEM_NAME).text
            products.append(name)
        return products

    @allure.step("Получение цены товара '{product_name}'")
    def get_price(self, product_name):
        items = self.driver.find_elements(*self.CART_ITEM)
        for item in items:
            name = item.find_element(*self.ITEM_NAME).text
            if name == product_name:
                return item.find_element(*self.ITEM_PRICE).text
        raise ValueError("The product name is not found")

    @allure.step("Удаление товара '{product_name}' из корзины")
    def delete_item(self, product_name):
        items = self.driver.find_elements(*self.CART_ITEM)
        for item in items:
            name = item.find_element(*self.ITEM_NAME).text
            if name == product_name:
                item.find_element(*self.DELETE_BUTTON).click()
                return self
        raise ValueError("The product name is not found")

    @allure.step("Проверка, что корзина пуста")
    def is_empty(self):
        return len(self.driver.find_elements(*self.CART_ITEM)) == 0

    @allure.step("Переход на страницу проверки заказа")
    def go_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
        return CheckoutPage(self.driver)



