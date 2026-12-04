from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")

    def is_loaded(self):
        return self._find(self.CHECKOUT_BUTTON).is_displayed()

    def get_items_count(self):
        return len(self.driver.find_elements(*self.CART_ITEMS))