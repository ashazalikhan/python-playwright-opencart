'''
add product to cart functionality test case

1. open application in browser
2. locate search box on home page
3.enter valid product name in search box and click on search button
4. verify that product is displayed in search results
5. click on product link to navigate to product details page
6.on product page update product quantiy
7.click on add to cart button
8.verify that product is added to cart successfully and success message is displayed

expected result -> after submitting valid product name in search box system should display the product in search results and user should be able to see the searched product in the list of search results. After clicking on add to cart button system should add the product to cart successfully and success message should be displayed
'''


from playwright.sync_api import expect
import pytest
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage
from config import Config

@pytest.mark.regression
def test_add_product_to_cart(page):
    #test data
    product_name = Config.product_name
    product_quantity = Config.product_quantity

    #page object initialization
    home_page = HomePage(page)
    search_results_page = SearchResultsPage(page)

    #search for product
    home_page.enter_product_name(product_name)
    home_page.click_search()

    #select product from search results
    product_page = search_results_page.select_product(product_name)

    #set quantitiy and add to cart
    product_page.set_quantity(product_quantity)
    product_page.add_to_cart()

    #ensure success message is displayed after adding product to cart
    expect(product_page.get_confirmation_message()).to_be_visible(timeout=5000)