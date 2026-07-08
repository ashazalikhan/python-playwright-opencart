'''
Test case : user registration functionality

Test STEPS:

1. open application in browser
2. navigare to my account menu and click on register
3. enter user details 
- first name
- last name
- email address
-telephone number
- password and confirm password

4. accept privacy policy and click on continue button
5. verify that user is registered successfully  and confirmation message is displayed



expected result -> affter submitting vallid details syster should display the message "your account has been created"
'''
import pytest

from pages.home_page import HomePage
from pages.registration_page import RegistrationPage
from utilities.random_data_util import RandomDataUtil
from playwright.sync_api import expect

@pytest.mark.sanity
def test_user_registration(page):
    home_page=HomePage(page)
    registration_page=RegistrationPage(page)

    home_page.click_my_account()
    home_page.click_register()

    #generating random email address to avoid duplicate registration from utils package
    random_data=RandomDataUtil()
    first_name=random_data.get_first_name()
    last_name=random_data.get_last_name()
    email=random_data.get_email()
    telephone=random_data.get_phone_number()
    password=random_data.get_password()

    registration_page.set_first_name(first_name)
    registration_page.set_last_name(last_name)
    registration_page.set_email(email)
    registration_page.set_telephone(telephone)
    registration_page.set_password(password)
    registration_page.set_confirm_password(password)

    registration_page.set_privacy_policy()
    registration_page.click_continue()


    #confirmation message after successful registration
    confirmation_msg=registration_page.get_confirmation_msg()

    #assert that the confirmation message is displayed
    expect(confirmation_msg).to_have_text("Your Account Has Been Created!")
    
