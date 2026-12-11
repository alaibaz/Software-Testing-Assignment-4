from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def cart_with_two_products(driver):
    LoginPage(driver).login()
    inventory = InventoryPage(driver)
    inventory.add_product("sauce-labs-backpack")
    inventory.add_product("sauce-labs-bike-light")
    inventory.open_cart()
    return CartPage(driver)


def test_TC13_open_shopping_cart(driver):
    cart = cart_with_two_products(driver)
    assert "cart" in driver.current_url
    assert cart.item_count() == 2


def test_TC14_verify_cart_product_details(driver):
    cart = cart_with_two_products(driver)
    assert set(cart.item_names()) == {"Sauce Labs Backpack", "Sauce Labs Bike Light"}
    assert len(cart.texts(cart.PRICES)) == 2
    assert cart.texts(cart.QUANTITIES) == ["1", "1"]
    assert len(cart.texts(cart.DESCRIPTIONS)) == 2


def test_TC15_remove_product_from_cart(driver):
    cart = cart_with_two_products(driver)
    cart.remove_product("sauce-labs-backpack")
    assert cart.item_count() == 1
    assert cart.item_names() == ["Sauce Labs Bike Light"]


def test_TC16_continue_shopping(driver):
    cart = cart_with_two_products(driver)
    cart.continue_shopping()
    assert "inventory" in driver.current_url
