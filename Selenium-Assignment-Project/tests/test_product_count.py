import pytest
from selenium import webdriver
from pages.search_results_page import SearchResultsPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_product_count(driver):
    driver.get("https://example.com/search?q=mobile")  # Replace with actual site URL
    results = SearchResultsPage(driver)
    results.apply_brand_filter()
    count = results.get_product_count()
    assert count > 0, "No products found after applying brand filter!"
