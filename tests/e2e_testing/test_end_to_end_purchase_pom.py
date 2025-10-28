import os
import sys

from page_objects.checkout import CheckoutPage

# Add parent directory to sys.path to import PageObjects package properly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from selenium import webdriver

# Chrome driver service import
from selenium.webdriver.chrome.service import Service

# Selenium utilities
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

# Import page objects
from page_objects.login import LoginPage
from page_objects.shop import ShopPage


def test_e2e(browserInstance):
    # 'browserInstance' is a fixture (likely from pytest) providing a ready-to-use WebDriver instance
    driver = browserInstance

    # Open the login page URL
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")

    # Initialize page objects, passing WebDriver instance
    loginPage = LoginPage(driver)
    shopPage = ShopPage(driver)
    checkoutPage = CheckoutPage(driver)

    # Login flow
    print(loginPage.get_Title_of_Page())  # (assuming this method returns page title)
    loginPage.login("rahulshettyacademy", "learning")

    # Shop flow: Add product and navigate to cart
    print(shopPage.get_Title_of_Page())
    shopPage.add_product_to_cart("blackberry")  # Add product by name
    shopPage.go_to_cart()  # Go to cart page

    # Checkout flow: Fill delivery address and proceed
    print(checkoutPage.get_Title_of_Page())
    checkoutPage.proceed_to_checkout_Order()
    checkoutPage.enter_delivery_Address("Ind")  # Partial country name for dropdown selection

    # Validate order success message
    checkoutPage.validate_order()
