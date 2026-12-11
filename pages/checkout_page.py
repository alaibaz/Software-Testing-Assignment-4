from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage


class CheckoutPage(BasePage):
    FIRST = (By.ID, "first-name")
    LAST = (By.ID, "last-name")
    POSTAL = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    SUMMARY_SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    SUMMARY_TAX = (By.CLASS_NAME, "summary_tax_label")
    SUMMARY_TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    BACK_HOME = (By.ID, "back-to-products")
    CANCEL = (By.ID, "cancel")

    def enter_information(self, first="Alaiba", last="Student", postal="75000"):
        for locator, value in ((self.FIRST, first), (self.LAST, last), (self.POSTAL, postal)):
            element = self.wait.until(EC.visibility_of_element_located(locator))
            element.clear()
            if value:
                element.send_keys(value)
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE)).click()

    def error_message(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERROR)).text

    def amount(self, locator):
        value = self.wait.until(EC.visibility_of_element_located(locator)).text.split("$")[-1]
        return float(value)

    def finish(self):
        self.wait.until(EC.element_to_be_clickable(self.FINISH)).click()
        self.wait.until(EC.url_contains("checkout-complete"))
