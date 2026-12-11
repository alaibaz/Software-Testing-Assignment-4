from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def complete_checkout(driver):
    LoginPage(driver).login()
    inventory = InventoryPage(driver)
    inventory.add_product("sauce-labs-backpack")
    inventory.open_cart()
    CartPage(driver).checkout()
    checkout = CheckoutPage(driver)
    checkout.enter_information("Alaiba", "Student", "75000")
    return checkout


def test_TC24_finish_order(driver):
    checkout = complete_checkout(driver)
    checkout.finish()
    assert "checkout-complete" in driver.current_url
    assert "Thank you for your order" in checkout.text(checkout.COMPLETE_HEADER)


def test_TC25_back_home_after_order(driver):
    checkout = complete_checkout(driver)
    checkout.finish()
    checkout.click(checkout.BACK_HOME)
    assert "inventory" in driver.current_url


def test_TC26_logout(driver):
    LoginPage(driver).login()
    InventoryPage(driver).logout()
    assert driver.current_url.rstrip("/") == "https://www.saucedemo.com"
    assert LoginPage(driver).visible(LoginPage.LOGIN_BUTTON).is_displayed()
