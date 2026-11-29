from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.cart_page import CartPage


class ProductsPage(BasePage):

    PRODUCTS = By.CSS_SELECTOR, ".inventory_item"
    PRODUCT_NAME = By.CSS_SELECTOR, ".inventory_item_name"
    ADD_TO_CART = By.CSS_SELECTOR, "button"
    CART_BUTTON = By.CSS_SELECTOR, "[data-test='shopping-cart-link']"

    def add_to_cart(self, product_name):
        products = self.driver.find_elements(*self.PRODUCTS)
        for product in products:
            name = product.find_element(*self.PRODUCT_NAME).text
            if name == product_name:
                button = product.find_element(*self.ADD_TO_CART)
                button.click()
                return self
        raise ValueError("The product was not added to the cart.")

    def go_to_cart(self):
        self.click(self.CART_BUTTON)
        return CartPage(self.driver)

