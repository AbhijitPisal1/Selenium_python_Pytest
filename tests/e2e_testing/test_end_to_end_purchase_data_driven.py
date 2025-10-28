import os
import sys
import json
import pytest

# Add project root directory to sys.path to enable imports from PageObjects
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from page_objects.login import LoginPage
from page_objects.shop import ShopPage
from page_objects.checkout import CheckoutPage

# Load test data from external JSON file as a list of dictionaries
test_data_path = '../../data/testData.json'
with open(test_data_path) as f:
    testdata = json.load(f)
    test_list = testdata['data']

"""
@pytest.mark.parametrize usage:
- Decorator used to run the test function multiple times with different data inputs.
- Here, 'test_list_item' is each dictionary entry from the loaded JSON data.
- Each run will pass 'test_list_item' as an argument to the test function.
"""
@pytest.mark.parametrize("test_list_item", test_list)
def test_e2e(browserInstance, test_list_item):

    # Use the fixture to initialize WebDriver instance
    driver = browserInstance
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")

    # Initialize Page Object classes with the driver
    loginPage = LoginPage(driver)
    shopPage = ShopPage(driver)
    checkoutPage = CheckoutPage(driver)

    # Perform login with credentials from test data
    print(loginPage.get_Title_of_Page())  # (assuming this method returns page title)
    loginPage.login(test_list_item["userEmail"], test_list_item["userPassword"])

    # Add product to cart based on product name from test data
    print(shopPage.get_Title_of_Page())
    shopPage.add_product_to_cart(test_list_item["productName"])

    # Navigate to cart/checkout page
    shopPage.go_to_cart()

    # Proceed with checkout process using country info from test data
    print(checkoutPage.get_Title_of_Page())
    checkoutPage.proceed_to_checkout_Order()
    checkoutPage.enter_delivery_Address(test_list_item["country"])

    # Verify order success message
    checkoutPage.validate_order()
