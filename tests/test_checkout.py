import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def open_checkout(driver):
    LoginPage(driver).login()
    inventory = InventoryPage(driver)
    inventory.add_product("sauce-labs-backpack")
    inventory.open_cart()
    CartPage(driver).checkout()
    return CheckoutPage(driver)


def test_TC17_open_checkout_information_page(driver):
    checkout = open_checkout(driver)
    assert "checkout-step-one" in driver.current_url
    assert checkout.visible(checkout.FIRST).is_displayed()


@pytest.mark.parametrize(
    "first,last,postal,expected",
    [
        ("", "", "", "First Name is required"),
        ("", "Student", "75000", "First Name is required"),
        ("Alaiba", "", "75000", "Last Name is required"),
        ("Alaiba", "Student", "", "Postal Code is required"),
    ],
    ids=["empty-form", "missing-first-name", "missing-last-name", "missing-postal-code"],
)
def test_TC18_to_TC21_checkout_required_field_validation(driver, first, last, postal, expected):
    checkout = open_checkout(driver)
    checkout.enter_information(first, last, postal)
    assert expected in checkout.error_message()


def test_TC22_checkout_with_valid_information(driver):
    checkout = open_checkout(driver)
    checkout.enter_information("Alaiba", "Student", "75000")
    assert "checkout-step-two" in driver.current_url
    assert checkout.visible(checkout.FINISH).is_displayed()


def test_TC23_checkout_overview_totals_are_consistent(driver):
    checkout = open_checkout(driver)
    checkout.enter_information("Alaiba", "Student", "75000")
    subtotal = checkout.amount(checkout.SUMMARY_SUBTOTAL)
    tax = checkout.amount(checkout.SUMMARY_TAX)
    total = checkout.amount(checkout.SUMMARY_TOTAL)
    item_prices = [float(price.replace("$", "")) for price in checkout.texts(("class name", "inventory_item_price"))]
    assert round(sum(item_prices), 2) == round(subtotal, 2)
    assert round(subtotal + tax, 2) == round(total, 2)
