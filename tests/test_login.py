from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

BASE_URL = "https://www.saucedemo.com/"


def test_TC01_open_website(driver):
    assert driver.current_url == BASE_URL
    assert LoginPage(driver).visible(LoginPage.LOGIN_BUTTON).is_displayed()


def test_TC02_verify_login_page_title(driver):
    assert driver.title == "Swag Labs"


def test_TC03_valid_login(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    assert "inventory" in driver.current_url


def test_TC04_invalid_login(driver):
    login = LoginPage(driver)
    login.login("invalid_user", "wrong_password")
    assert "Username and password do not match" in login.error_message()


def test_TC05_verify_products_after_login(driver):
    LoginPage(driver).login()
    assert len(driver.find_elements(By.CLASS_NAME, "inventory_item")) > 0


def test_TC06_open_navigation_menu(driver):
    LoginPage(driver).login()
    inventory = InventoryPage(driver)
    inventory.click(inventory.MENU)
    assert inventory.visible((By.ID, "logout_sidebar_link")).is_displayed()


def test_TC07_add_one_product_to_cart(driver):
    LoginPage(driver).login()
    inventory = InventoryPage(driver)
    inventory.add_product("sauce-labs-backpack")
    assert inventory.cart_count() == 1
