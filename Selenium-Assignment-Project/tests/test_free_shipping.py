import pytest
from selenium import webdriver
from pages.search_results_page import SearchResultsPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_free_shipping(driver):
    driver.get("https://example.com/search?q=laptop")  # Replace with actual site URL
    results = SearchResultsPage(driver)
    results.apply_brand_filter()
    results.apply_free_shipping_filter()
    count = results.get_product_count()
    assert count > 0, "No products found with free shipping!"
