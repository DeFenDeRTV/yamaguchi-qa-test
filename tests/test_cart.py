import pytest
from selenium import webdriver
from pages.product_page import ProductPage
from pages.cart_page import CartPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.delete_all_cookies()
    yield driver
    driver.quit()

def test_add_to_cart(driver):
    driver.get("https://www.yamaguchi.ru/massazhnyie-kresla/yamaguchi-xd-robot") 
    
    product_page = ProductPage(driver)
    expected_name = product_page.get_title()
    product_page.add_to_cart()

    cart_page = CartPage(driver)
    cart_item_name = cart_page.get_first_item_name()

    assert cart_page.get_items_count() > 0, "Cart is empty, item not added!"
    
    # Check that the key part of the product name matches
    assert "XD Robot" in cart_item_name or cart_item_name in expected_name, f"Name mismatch: expected '{expected_name}', got '{cart_item_name}'"

def test_remove_from_cart(driver):
    driver.get("https://www.yamaguchi.ru/massazhnyie-kresla/yamaguchi-xd-robot")
    product_page = ProductPage(driver)
    product_page.add_to_cart()

    cart_page = CartPage(driver)
    cart_page.delete_first_item()

    # After deletion, verify the cart is empty
    assert cart_page.get_items_count() == 0, "Item was not removed from cart!"