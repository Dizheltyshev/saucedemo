from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage
from config.settings import Config

class LoginPage(BasePage):
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    def load(self):
        self.driver.get(Config.BASE_URL)
        return self

    def is_loaded(self):
        return self._find(self.LOGIN_BUTTON).is_displayed()

    def login(self, user):
        self._type(self.USERNAME_INPUT, user.username)
        self._type(self.PASSWORD_INPUT, user.password)
        self._click(self.LOGIN_BUTTON)
        return InventoryPage(self.driver)

    def get_error_text(self):
        return self._find(self.ERROR_MESSAGE).text