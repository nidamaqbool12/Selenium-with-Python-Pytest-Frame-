from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class BasePage:
    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator):
        """Wait until element is clickable and click."""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def send_keys(self, locator, text):
        """Wait until visible then type text."""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.send_keys(text)

    def clear(self, locator):
        """Wait until visible then clear."""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()

    def get_text(self, locator):
        """Wait until visible and return its text."""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def get_elements(self, locator):
        """Wait until elements are present and return list."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def wait_for_element(self, locator):
        """Wait for presence of element."""
        return self.wait.until(EC.presence_of_element_located(locator))

    def wait_for_visible(self, locator):
        """Wait for element to be visible."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def pause(self, seconds):
        """Static sleep (use only when necessary)."""
        time.sleep(seconds)
