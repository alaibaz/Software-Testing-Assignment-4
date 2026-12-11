"""Assignment 4: 15 independent acceptance tests required by the brief."""
from decimal import Decimal
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

BASE_URL = "https://www.saucedemo.com/"
USER = "standard_user"
PASSWORD = "secret_sauce"
LOCKED_USER = "locked_out_user"
FIRST = "Alaiba"
LAST = "Student"
POSTAL = "75000"
BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"


def login(driver, username=USER, password=PASSWORD):
    LoginPage(driver).login(username, password)


def add_one_and_open_cart(driver, product=BACKPACK):
    login(driver)
    inventory = InventoryPage(driver)
    inventory.add_product(product)
    inventory.open_cart()
    return CartPage(driver)


def start_checkout(driver, product=BACKPACK):
    cart = add_one_and_open_cart(driver, product)
    cart.checkout()
    return CheckoutPage(driver)


def enter_customer_details(checkout):
    checkout.enter_information(FIRST, LAST, POSTAL)


def money(text):
    return Decimal(text.replace("$", "").strip())


def test_TC01_valid_login_displays_inventory(driver):
    """Start: logged out; Inputs: standard_user/secret_sauce; expect inventory."""
    login(driver)
    assert "/inventory.html" in driver.current_url
    assert InventoryPage(driver).visible(InventoryPage.TITLE).text == "Products"


def test_TC02_invalid_password_shows_error_and_keeps_login_page(driver):
    """Start: logged out; Inputs: standard_user/wrong; expect login error."""
    LoginPage(driver).login(USER, "incorrect_password")
    page = LoginPage(driver)
    assert "Username and password do not match" in page.error_message()
    assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/")
    assert page.visible(page.LOGIN_BUTTON).is_displayed()


def test_TC03_add_named_product_and_verify_quantity_one(driver):
    """Start: logged out; Input: Sauce Labs Backpack; expect cart item qty 1."""
    login(driver)
    inventory = InventoryPage(driver)
    inventory.add_product(BACKPACK)
    inventory.open_cart()
    cart = CartPage(driver)
    assert cart.item_names() == ["Sauce Labs Backpack"]
    assert cart.texts(cart.QUANTITIES) == ["1"]


def test_TC04_remove_product_and_verify_empty_cart(driver):
    """Start: logged out; Input: Sauce Labs Backpack; expect empty cart."""
    cart = add_one_and_open_cart(driver)
    cart.remove_product(BACKPACK)
    assert cart.item_names() == []
    assert cart.item_count() == 0


def test_TC05_checkout_missing_required_field_is_blocked(driver):
    """Start: logged out; Input: item plus blank first name; expect validation."""
    checkout = start_checkout(driver)
    checkout.enter_information("", LAST, POSTAL)
    assert "First Name is required" in checkout.error_message()
    assert "checkout-step-one" in driver.current_url
    assert checkout.visible(checkout.FIRST).is_displayed()


def test_TC06_valid_checkout_displays_order_confirmation(driver):
    """Start: logged out; Inputs: item and fictional customer details; expect confirmation."""
    checkout = start_checkout(driver)
    enter_customer_details(checkout)
    assert "checkout-step-two" in driver.current_url
    checkout.finish()
    assert "checkout-complete" in driver.current_url
    assert "Thank you for your order" in checkout.text(checkout.COMPLETE_HEADER)


def test_TC07_locked_out_account_displays_locked_error(driver):
    """Start: logged out; Inputs: locked_out_user/secret_sauce; expect locked message."""
    page = LoginPage(driver)
    page.login(LOCKED_USER, PASSWORD)
    assert "locked out" in page.error_message().lower()
    assert page.visible(page.LOGIN_BUTTON).is_displayed()
    assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/")


def test_TC08_login_and_logout_returns_to_login_form(driver):
    """Start: logged out; Action: login then menu logout; expect login form."""
    login(driver)
    InventoryPage(driver).logout()
    page = LoginPage(driver)
    assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/")
    assert page.visible(page.LOGIN_BUTTON).is_displayed()


def test_TC09_product_detail_matches_inventory_name_and_price(driver):
    """Start: logged out; Input: Sauce Labs Backpack; expect matching detail name/price."""
    login(driver)
    inventory = InventoryPage(driver)
    # Locate the Backpack by its visible product name instead of relying on
    # SauceDemo's generated item index (which can change).
    listing = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.XPATH, "//a[.//div[normalize-space()='Sauce Labs Backpack']]"))
    )
    card = listing.find_element(By.XPATH, "./ancestor::div[contains(@class,'inventory_item')]")
    listed_name = card.find_element(By.CLASS_NAME, "inventory_item_name").text
    listed_price = card.find_element(By.CLASS_NAME, "inventory_item_price").text
    listing.click()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_details_name")))
    detail_name = driver.find_element(By.CLASS_NAME, "inventory_details_name").text
    detail_price = driver.find_element(By.CLASS_NAME, "inventory_details_price").text
    assert detail_name == listed_name == "Sauce Labs Backpack"
    assert detail_price == listed_price


def test_TC10_sort_full_inventory_by_price_low_to_high(driver):
    """Start: logged out; Input: Price (low to high); expect all prices ascending."""
    login(driver)
    sort = Select(driver.find_element(By.CLASS_NAME, "product_sort_container"))
    sort.select_by_value("lohi")
    WebDriverWait(driver, 10).until(lambda d: d.find_elements(By.CLASS_NAME, "inventory_item_price"))
    prices = [money(e.text) for e in driver.find_elements(By.CLASS_NAME, "inventory_item_price")]
    assert len(prices) == 6
    assert prices == sorted(prices)


def test_TC11_sort_full_inventory_by_name_z_to_a(driver):
    """Start: logged out; Input: Name (Z to A); expect all names descending."""
    login(driver)
    Select(driver.find_element(By.CLASS_NAME, "product_sort_container")).select_by_value("za")
    names = InventoryPage(driver).product_names()
    assert len(names) == 6
    assert names == sorted(names, key=str.casefold, reverse=True)


def test_TC12_add_two_distinct_products_and_verify_cart(driver):
    """Start: logged out; Inputs: Backpack and Bike Light; expect badge 2 and both names."""
    login(driver)
    inventory = InventoryPage(driver)
    inventory.add_product(BACKPACK)
    inventory.add_product(BIKE_LIGHT)
    WebDriverWait(driver, 15).until(lambda d: inventory.cart_count() == 2)
    assert inventory.cart_count() == 2
    inventory.open_cart()
    cart = CartPage(driver)
    assert set(cart.item_names()) == {"Sauce Labs Backpack", "Sauce Labs Bike Light"}


def test_TC13_continue_shopping_preserves_selected_product(driver):
    """Start: logged out; Input: Backpack; open cart then Continue Shopping."""
    cart = add_one_and_open_cart(driver)
    cart.continue_shopping()
    WebDriverWait(driver, 15).until(EC.url_contains("/inventory.html"))
    assert "/inventory.html" in driver.current_url
    inventory = InventoryPage(driver)
    assert inventory.cart_count() == 1
    inventory.open_cart()
    assert CartPage(driver).item_names() == ["Sauce Labs Backpack"]


def test_TC14_two_item_checkout_subtotal_and_total_are_correct(driver):
    """Start: logged out; Inputs: two products and customer details; verify subtotal+tax."""
    login(driver)
    inventory = InventoryPage(driver)
    inventory.add_product(BACKPACK)
    inventory.add_product(BIKE_LIGHT)
    inventory.open_cart()
    CartPage(driver).checkout()
    checkout = CheckoutPage(driver)
    enter_customer_details(checkout)
    prices = [money(e.text) for e in driver.find_elements(By.CLASS_NAME, "inventory_item_price")]
    subtotal = checkout.amount(checkout.SUMMARY_SUBTOTAL)
    tax = checkout.amount(checkout.SUMMARY_TAX)
    total = checkout.amount(checkout.SUMMARY_TOTAL)
    assert len(prices) == 2
    assert sum(prices) == Decimal(str(subtotal))
    assert Decimal(str(subtotal)) + Decimal(str(tax)) == Decimal(str(total))


def test_TC15_cancel_checkout_information_returns_to_cart_with_item(driver):
    """Start: logged out; Input: Backpack; cancel checkout information; expect item in cart."""
    cart = add_one_and_open_cart(driver)
    cart.checkout()
    assert "checkout-step-one" in driver.current_url
    cancel = WebDriverWait(driver, 15).until(
        EC.element_to_be_clickable((By.ID, "cancel"))
    )
    cancel.click()
    WebDriverWait(driver, 15).until(EC.url_contains("/cart.html"))
    assert "/cart.html" in driver.current_url
    assert CartPage(driver).item_names() == ["Sauce Labs Backpack"]
