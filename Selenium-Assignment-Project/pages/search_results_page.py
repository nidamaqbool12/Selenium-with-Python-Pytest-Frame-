from selenium.webdriver.common.by import By
from .base_page import BasePage

class SearchResultsPage(BasePage):
    BRAND_SECTION = (By.XPATH, "//span[contains(text(),'Brand')]")
    BRAND_FILTER = (By.XPATH, "(//label[contains(@for,'brand')])[1]")
    FREE_SHIPPING_FILTER = (By.XPATH, "//label[contains(., 'Free Shipping')]")
    PRODUCT_TITLES = (By.XPATH, "//div[contains(@class,'product')]//h2 | //div[contains(@class,'product')]//span[@class='title']")

    def wait_for_filters_to_load(self):
        self.wait_for_visible(self.BRAND_SECTION)

    def apply_brand_filter(self):
        self.wait_for_filters_to_load()
        self.click(self.BRAND_FILTER)
        self.pause(2)  # allow refresh

    def apply_free_shipping_filter(self):
        self.wait_for_visible(self.FREE_SHIPPING_FILTER)
        self.click(self.FREE_SHIPPING_FILTER)
        self.pause(2)

    def get_product_count(self):
        products = self.get_elements(self.PRODUCT_TITLES)
        return len(products)
