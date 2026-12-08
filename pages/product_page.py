from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ProductPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.add_to_cart_btn = (By.CSS_SELECTOR, "button.add-to-cart")
        self.product_title = (By.CSS_SELECTOR, "h1")
        # Точный селектор кнопки в модальном окне
        self.go_to_cart_btn = (By.CSS_SELECTOR, "a.cart-modal-d__btn")

    def get_title(self):
        return self.wait.until(EC.visibility_of_element_located(self.product_title)).text

    def add_to_cart(self):
        # Ждем кнопку добавления и кликаем
        btn = self.wait.until(EC.element_to_be_clickable(self.add_to_cart_btn))
        btn.click()
        
        # Ждем появления модального окна и кликаем по ссылке "Перейти в корзину"
        go_to_cart = self.wait.until(EC.element_to_be_clickable(self.go_to_cart_btn))
        go_to_cart.click()
        
        # Ждем, пока URL изменится на /cart
        self.wait.until(EC.url_contains("/cart"))