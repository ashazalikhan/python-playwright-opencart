'''
test case 1 user login functionality

1. open application in browser
2. navigate to my account menu on home page
3. click on login link
4. enter an invalid email address and password
5. click on login button
6. verify that the error message is displayed indicating invalid login credentials


expected result -> after submitting invalid login credentials system should display the error message "Warning: No match for E-Mail Address and/or Password." and user should not be able to login



test case 2: very with valid login credentials

1. open application in browser
2. navigate to my account menu on home page
3. click on login link
4. enter a valid email address and password
5. click on login button
6. verify that user is logged in successfully and user is redirected to my account page]

expected result -> after submitting valid login credentials system should redirect user to my account page and user should be able to login successfully

valid credentials come from conftest.py

'''
#home page login page and my account page are imported from pages package

import pytest
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_account_page import MyAccountPage
from playwright.sync_api import expect
#need to import the credentials from conftest.py
from config import Config


#invalid first
@pytest.mark.sanity
def test_invalid_login(page):
    home_page=HomePage(page)
    login_page=LoginPage(page)

    home_page.click_my_account()
    home_page.click_login()

    login_page.set_email(Config.invalid_email)
    login_page.set_password(Config.invalid_password)
    login_page.click_login()

    page.wait_for_timeout(3000)

    expect(login_page.get_login_error()).to_be_visible(timeout=5000)

#valid credentials
def test_valid_login(page):
    home_page=HomePage(page)
    login_page=LoginPage(page)
    my_account_page=MyAccountPage(page)

    home_page.click_my_account()
    home_page.click_login()

    login_page.set_email(Config.email)
    login_page.set_password(Config.password)
    login_page.click_login()

    page.wait_for_timeout(3000)

    expect(my_account_page.get_my_account_page_heading()).to_be_visible(timeout=5000)
