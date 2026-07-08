'''
product search test cases


1. open application in browser
2. locate search box on home page
3.enter valid product name in search box and click on search button
4. verify that product is displayed in search results
5.check if searched product appears in the list of search results


expected result -> after submitting valid product name in search box system should display the product in search results and user should be able to see the searched product in the list of search results
'''


from playwright.sync_api import expect
import pytest
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from config import Config


@pytest.mark.sanity
@pytest.mark.regression
def test_product_search(page):
    #reading product name from config file
    product_name = Config.product_name

    #process of searching product on home page and verifying the search results
    home_page = HomePage(page)
    search_results_page = SearchResultsPage(page)

    home_page.enter_product_name(product_name)
    home_page.click_search()

    expect(search_results_page.get_search_results_page_header()).to_be_visible(timeout=5000)

    expect(search_results_page.is_product_exist(product_name)).to_be_visible(timeout=5000)

