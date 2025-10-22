from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.service import Service

# Launch the Chrome browser
driver = webdriver.Chrome()

# Navigate to the Angular practice site
driver.get("https://rahulshettyacademy.com/angularpractice/")

# Click on the 'Shop' link to view available products
# NOTE: Using `find_element_by_css_selector()` which is a deprecated method in modern Selenium versions (v4+).
# It's now recommended to use: `find_element(By.CSS_SELECTOR, "selector")`
driver.find_element_by_css_selector("a[href*='shop']").click()

# Locate all product cards using XPath
# Each card represents a product available for purchase
products = driver.find_elements_by_xpath("//div[@class='card h-100']")

# Iterate through each product to find a specific item
for product in products:
    # Extract the product name from within the product card
    productName = product.find_element_by_xpath("div/h4/a").text

    # If the product is "Blackberry", click the "Add to cart" button
    if productName == "Blackberry":
        product.find_element_by_xpath("div/button").click()

# Click on the cart (Checkout) button to proceed
driver.find_element_by_css_selector("a[class*='btn-primary']").click()

# Click on the "Proceed to Checkout" button on the cart page
driver.find_element_by_xpath("//button[@class='btn btn-success']").click()

# Begin the checkout process by entering partial country name
driver.find_element_by_id("country").send_keys("ind")

# Wait until "India" appears in the dynamic suggestion list
# This ensures the suggestion has loaded before interaction
wait = WebDriverWait(driver, 7)
wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT, "India")))

# Select "India" from the dropdown suggestions
driver.find_element_by_link_text("India").click()

# Click on the terms and conditions checkbox
driver.find_element_by_xpath("//div[@class='checkbox checkbox-primary']").click()

# Submit the form to complete the purchase
driver.find_element_by_css_selector("[type='submit']").click()

# Capture the success message shown after form submission
successText = driver.find_element_by_class_name("alert-success").text

# Assert that the success message contains expected confirmation text
assert "Success! Thank you!" in successText

# Take a screenshot of the confirmation page for evidence/logging
driver.get_screenshot_as_file("screen.png")


"""
NOTE: Methods like `find_element_by_css_selector()` were deprecated starting Selenium 4 (2021).
They still work in early Selenium 4 versions but are removed in later releases.

The recommended approach is to use:
    driver.find_element(By.CSS_SELECTOR, "selector")

This is clearer, more consistent, and fully supported in current and future Selenium versions.
Always prefer the `By` syntax over deprecated methods.
"""
