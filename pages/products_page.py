import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from pages.base_page import BasePage
from pages.cart_page import CartPage


class ProductsPage(BasePage):

    PRODUCTS = By.CSS_SELECTOR, ".inventory_item"
    PRODUCT_NAME = By.CSS_SELECTOR, ".inventory_item_name"
    ADD_TO_CART = By.CSS_SELECTOR, "button"
    CART_BUTTON = By.CSS_SELECTOR, "[data-test='shopping-cart-link']"

    @allure.step("Добавление товара '{product_name}' в корзину")
    def add_to_cart(self, product_name):
        products = self.driver.find_elements(*self.PRODUCTS)
        for product in products:
            name = product.find_element(*self.PRODUCT_NAME).text
            if name == product_name:
                button = product.find_element(*self.ADD_TO_CART)
                button.click()
                return self
        raise ValueError("The product was not added to the cart.")

    @allure.step("Переход в корзину")
    def go_to_cart(self):
        self.click(self.CART_BUTTON)
        return CartPage(self.driver)

    def sort_by(self, sort_type):
        dropdown = Select(self.driver.find_element(By.CSS_SELECTOR, ".product_sort_container"))
        dropdown.select_by_index(sort_type)
        return self

    def get_product_prices(self):
        prices_elements = self.driver.find_elements(By.CSS_SELECTOR, ".inventory_item_price")
        result = []
        for element in prices_elements:
            tmp = element.text.replace("$", "").strip()
            result.append(float(tmp))
        return result

    def logout(self):
        menu = self.driver.find_element(By.CSS_SELECTOR, "[id='react-burger-menu-btn']")
        menu.click()
        logout_button = self.driver.find_element(By.CSS_SELECTOR, "[id='logout_sidebar_link']")
        logout_button.click()





