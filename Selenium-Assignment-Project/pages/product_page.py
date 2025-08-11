from selenium.webdriver.common.by import By
from .base_page import BasePage

class ProductPage(BasePage):
    FREE_SHIPPING_LABEL = (By.XPATH, "//span[contains(text(), 'Free Shipping')]")

    def has_free_shipping(self):
        elements = self.get_elements(self.FREE_SHIPPING_LABEL)
        return len(elements) > 0
