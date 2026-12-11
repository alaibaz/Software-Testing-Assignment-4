from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from .base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    NAMES = (By.CLASS_NAME, "inventory_item_name")
    SORT = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT = (By.ID, "logout_sidebar_link")

    def product_names(self):
        return [e.text for e in self.driver.find_elements(*self.NAMES)]

    def product_count(self):
        return len(self.driver.find_elements(*self.ITEMS))

    def sort_by(self, value):
        Select(self.wait.until(EC.element_to_be_clickable(self.SORT))).select_by_value(value)

    def add_product(self, product_id):
        locator = (By.ID, f"add-to-cart-{product_id}")
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        # Wait until SauceDemo updates the cart badge after the click.
        self.wait.until(lambda d: self.cart_count() >= 1)

    def remove_product(self, product_id):
        locator = (By.ID, f"remove-{product_id}")
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()

    def logout(self):
        self.wait.until(EC.element_to_be_clickable(self.MENU)).click()
        self.wait.until(EC.visibility_of_element_located(self.LOGOUT))
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT)).click()
        self.wait.until(EC.url_to_be("https://www.saucedemo.com/"))
