from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.settings import Config

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.DEFAULT_TIMEOUT)

    def load(self):
        raise NotImplementedError

    def is_loaded(self):
        raise NotImplementedError

    def _find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def _click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        return self  # Chain of Invocations

    def _type(self, locator, text):
        element = self._find(locator)
        element.clear()
        element.send_keys(text)
        return self