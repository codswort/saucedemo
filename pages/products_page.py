import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.cart_page import CartPage


class ProductsPage(BasePage):

    PRODUCTS = By.CSS_SELECTOR, ".inventory_item"
    PRODUCT_NAME = By.CSS_SELECTOR, ".inventory_item_name"
    ADD_TO_CART = By.CSS_SELECTOR, ".btn_primary"
    CART_BUTTON = By.CSS_SELECTOR, "[data-test='shopping-cart-link']"
    SORT_D_N_D = By.CSS_SELECTOR, ".product_sort_container"
    PRODUCT_PRICE = By.CSS_SELECTOR, ".inventory_item_price"
    APP_LOGO = By.CSS_SELECTOR, ".app_logo"
    LOGOUT_LINK = By.ID, "logout_sidebar_link"

    @allure.step("Добавление товара '{product_name}' в корзину")
    def add_to_cart(self, product_name):
        products = self.driver.find_elements(*self.PRODUCTS)
        for product in products:
            name = product.find_element(*self.PRODUCT_NAME).text
            if name == product_name:
                product.find_element(*self.ADD_TO_CART).click()
                return self
        raise ValueError("The product was not added to the cart.")

    @allure.step("Переход в корзину")
    def go_to_cart(self):
        self.click(self.CART_BUTTON)
        return CartPage(self.driver)

    @allure.step("Сортировка товаров по индексу: {sort_type}")
    def sort_by(self, sort_type):
        dropdown = Select(self.driver.find_element(*self.SORT_D_N_D))
        dropdown.select_by_index(sort_type)
        return self

    @allure.step("Получение списка цен товаров")
    def get_product_prices(self):
        prices_elements = self.driver.find_elements(*self.PRODUCT_PRICE)
        result = []
        for element in prices_elements:
            tmp = element.text.replace("$", "").strip()
            result.append(float(tmp))
        return result

    @allure.step("Выход из системы")
    def logout(self):
        self.driver.find_element(By.CSS_SELECTOR, "[id='react-burger-menu-btn']").click()
        self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "[id='logout_sidebar_link']"))
        ).click()
        self.wait.until(EC.url_contains("saucedemo.com"))

    def get_logo_text(self):
        return  self.driver.find_element(*self.APP_LOGO).text
