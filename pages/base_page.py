from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, value):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        if value:
            element.send_keys(value)

    def text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def texts(self, locator):
        self.wait.until(EC.presence_of_all_elements_located(locator))
        return [element.text for element in self.driver.find_elements(*locator)]

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
