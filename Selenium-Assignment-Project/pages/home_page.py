from selenium.webdriver.common.by import By
from .base_page import BasePage

class HomePage(BasePage):
    SEARCH_BOX = (By.NAME, "q")
    SEARCH_BUTTON = (By.CLASS_NAME, "search-box__button--1oH7")

    def open(self, url):
        self.driver.get(url)

    def search_item(self, item_name):
        self.wait_for_visible(self.SEARCH_BOX)
        self.clear(self.SEARCH_BOX)
        self.send_keys(self.SEARCH_BOX, item_name)
        self.click(self.SEARCH_BUTTON)
