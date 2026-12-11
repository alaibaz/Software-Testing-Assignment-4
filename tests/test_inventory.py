from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def open_inventory(driver):
    LoginPage(driver).login()
    return InventoryPage(driver)


def test_TC08_product_inventory_is_displayed(driver):
    inventory = open_inventory(driver)
    assert "inventory" in driver.current_url
    assert inventory.product_count() > 0
    assert inventory.product_names()


def test_TC09_sort_products_name_a_to_z(driver):
    inventory = open_inventory(driver)
    inventory.sort_by("az")
    names = inventory.product_names()
    assert names == sorted(names, key=str.lower)


def test_TC10_sort_products_name_z_to_a(driver):
    inventory = open_inventory(driver)
    inventory.sort_by("za")
    names = inventory.product_names()
    assert names == sorted(names, key=str.lower, reverse=True)


def test_TC11_add_multiple_products_to_cart(driver):
    inventory = open_inventory(driver)
    inventory.add_product("sauce-labs-backpack")
    inventory.add_product("sauce-labs-bike-light")
    assert inventory.cart_count() == 2


def test_TC12_remove_product_from_inventory(driver):
    inventory = open_inventory(driver)
    inventory.add_product("sauce-labs-backpack")
    inventory.add_product("sauce-labs-bike-light")
    inventory.remove_product("sauce-labs-backpack")
    assert inventory.cart_count() == 1
