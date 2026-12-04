from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.cart_page import CartPage

class InventoryPage(BasePage):
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def is_loaded(self):
        return self._find(self.CART_LINK).is_displayed()

    def add_item_to_cart(self, item_name):
        locator = (
            By.XPATH,
            f"//div[text()='{item_name}']/ancestor::div[@class='inventory_item']//button",
        )
        self._click(locator)
        return self

    def get_cart_count(self):
        elements = self.driver.find_elements(*self.CART_BADGE)
        return int(elements[0].text) if elements else 0

    def go_to_cart(self):
        self._click(self.CART_LINK)
        return CartPage(self.driver)

    def logout(self):
        from pages.login_page import LoginPage
        self._click(self.MENU_BUTTON)
        self._click(self.LOGOUT_LINK)
        return LoginPage(self.driver)