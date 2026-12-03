import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.finish_page import FinishPage


class CheckoutPage(BasePage):

    FIRST_NAME = By.CSS_SELECTOR, "[id='first-name']"
    LAST_NAME = By.CSS_SELECTOR, "[id='last-name']"
    POSTAL_CODE = By.CSS_SELECTOR, "[id='postal-code']"
    CONTINUE_BUTTON = By.CSS_SELECTOR, ".submit-button"
    CART_ITEM = By.CSS_SELECTOR, ".cart_item"
    ITEM_NAME = By.CSS_SELECTOR, ".inventory_item_name"
    ITEM_PRICE = By.CSS_SELECTOR, ".inventory_item_price"
    SUM_WITHOUT_TAX = By.CSS_SELECTOR, ".summary_subtotal_label"
    TAX = By.CSS_SELECTOR, ".summary_tax_label"
    TOTAL = By.CSS_SELECTOR, ".summary_total_label"
    FINISH_BUTTON = By.CSS_SELECTOR, "[id='finish']"

    @allure.step("Ожидание открытия страницы 1 проверки заказа")
    def wait_until_opened_one(self):
        self.wait.until(EC.url_contains("/checkout-step-one.html"))
        return self

    @allure.step("Ожидание открытия страницы 2 проверки заказа")
    def wait_until_opened_two(self):
        self.wait.until(EC.url_contains("/checkout-step-two.html"))
        return self

    @allure.step("Ввод информации о доставке")
    def fill_info(self, customer):
        self.wait.until(EC.visibility_of_element_located((By.ID, "first-name")))
        f_name = self.driver.find_element(*self.FIRST_NAME)
        l_name = self.driver.find_element(*self.LAST_NAME)
        p_code = self.driver.find_element(*self.POSTAL_CODE)

        f_name.send_keys(customer.first_name)
        l_name.send_keys(customer.last_name)
        p_code.send_keys(customer.postal_code)
        self.driver.find_element(*self.CONTINUE_BUTTON).click()
        return self

    @allure.step("Получение списка товаров на странице проверки заказа")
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

    @allure.step("Получение суммы заказа без учета комиссии")
    def get_sum_without_tax(self):
        sum_element = self.driver.find_element(*self.SUM_WITHOUT_TAX)
        tmp = sum_element.text.replace("Item total: $", "").strip()
        return float(tmp)

    @allure.step("Получение стоимости комиссии")
    def get_tax_amount(self):
        tax_element = self.driver.find_element(*self.TAX)
        tmp = tax_element.text.replace("Tax: $", "").strip()
        return float(tmp)

    @allure.step("Получение полной суммы заказа")
    def get_total_price(self):
        total = self.driver.find_element(*self.TOTAL)
        tmp = total.text.replace("Total: $", "").strip()
        return float(tmp)

    @allure.step("Переход на последнюю страницу")
    def go_to_finish(self):
        self.click(self.FINISH_BUTTON)
        return FinishPage(self.driver)
