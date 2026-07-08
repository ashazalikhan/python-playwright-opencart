#load data from data file
import pytest

from utilities.data_reader_util import read_json_data

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_account_page import MyAccountPage
from playwright.sync_api import expect
#need to import the credentials from conftest.py
from config import Config

#read test data from JSON file
json_test_data = read_json_data("testdata/logindata.json")

#invalid first
@pytest.mark.datadriven
@pytest.mark.parametrize("testName, email, password, expected", json_test_data)
def test_login_data_driven(page,testName,email,password,expected):
    home_page=HomePage(page)
    login_page=LoginPage(page)
    my_account_page=MyAccountPage(page)

    home_page.click_my_account()
    home_page.click_login()

    login_page.login(email,password)
    page.wait_for_timeout(3000)

    if expected == "success":
        expect(my_account_page.get_my_account_page_heading()).to_be_visible(timeout=5000)
    else:
        expect(login_page.get_login_error()).to_be_visible(timeout=5000)
    

    