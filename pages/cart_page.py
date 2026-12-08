from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.cart_items = (By.CSS_SELECTOR, ".product__description__name")
        self.item_name = (By.CSS_SELECTOR, ".product__description__name")
        self.delete_btn = (By.CSS_SELECTOR, ".prod-remove-new, .product__delete")
        
        # Updated selector for quantity based on real HTML
        self.quantity_value = (By.CSS_SELECTOR, ".product__quantity__value")

    def get_items_count(self):
        try:
            self.wait.until(EC.presence_of_element_located(self.cart_items))
        except TimeoutException:
            pass
        return len(self.driver.find_elements(*self.cart_items))

    def get_first_item_name(self):
        return self.wait.until(EC.visibility_of_element_located(self.item_name)).text
        
    def get_first_item_quantity(self):
        # Get the text inside the quantity div (e.g., "1")
        qty_element = self.wait.until(EC.visibility_of_element_located(self.quantity_value))
        # Use .strip() to remove any extra spaces or line breaks
        return qty_element.text.strip()

    def delete_first_item(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.delete_btn))
        btn.click()
        
        try:
            self.wait.until(EC.alert_is_present())
            alert = self.driver.switch_to.alert
            alert.accept()
        except TimeoutException:
            pass

        self.wait.until(EC.staleness_of(btn))