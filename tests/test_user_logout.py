'''
logout functionality test case


1. open application in browser
2. navigate to my account menu on home page
3. click on login link
4. enter a valid email address and password
5. click on login button
6. verify that user is logged in successfully and user is redirected to my account page
7. click on logout link
8. verify that user is logged out successfully and user is redirected to home page
9.click on contue button on logout page to return to home page

expected result -> after submitting valid login credentials system should redirect user to my account page and user should be able to login successfully. After clicking on logout link system should log out the user successfully and user should be redirected to home page

'''

from anaconda_cloud_auth import logout
import pytest
from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_account_page import MyAccountPage
from config import Config


@pytest.mark.regression
def test_user_logout(page):
    home_page=HomePage(page)
    login_page=LoginPage(page)
    my_account_page=MyAccountPage(page)

    #navigate to login page
    home_page.click_my_account()
    home_page.click_login()

    #enter valid login credentials and click on login button
    login_page.set_email(Config.email)
    login_page.set_password(Config.password)
    login_page.click_login()

    #verify my account page heading is visible after successful login
    expect(my_account_page.get_my_account_page_heading()).to_be_visible(timeout=5000)

    #perform logout
    logout_page = my_account_page.click_logout()
    
    #verify logout page heading is visible after successful logout and contunue buttion is visible
    expect(logout_page.get_continue_button()).to_be_visible(timeout=5000)

    #click on continue button to return to home page
    logout_page.click_continue()

    #verify home page is visible after clicking on continue button
    expect(page).to_have_title("Your Store", timeout=5000)


