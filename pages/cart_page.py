from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage


class CartPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "cart_item")
    NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRICES = (By.CLASS_NAME, "inventory_item_price")
    QUANTITIES = (By.CLASS_NAME, "cart_quantity")
    DESCRIPTIONS = (By.CLASS_NAME, "inventory_item_desc")
    CONTINUE = (By.ID, "continue-shopping")
    CHECKOUT = (By.ID, "checkout")

    def item_names(self):
        return [
            element.text
            for element in self.driver.find_elements(*self.NAMES)
        ]

    def item_count(self):
        return len(self.driver.find_elements(*self.ITEMS))

    def remove_product(self, product_id):
        locator = (By.ID, f"remove-{product_id}")
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()
        self.wait.until(
            lambda d: len(d.find_elements(*self.ITEMS)) == 0
        )

    def checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT)
        ).click()
        self.wait.until(
            EC.presence_of_element_located((By.ID, "first-name"))
        )
    def continue_shopping(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE)
        ).click()
        self.wait.until(
            EC.url_contains("inventory.html")
        )
