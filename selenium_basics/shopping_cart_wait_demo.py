import time
from selenium import webdriver

from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.implicitly_wait(2)  # Implicit wait for element availability

driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")

# Search for products containing "ber"
driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("ber")
time.sleep(4)  # Wait for search results to load (better to replace with explicit wait)

# Get list of filtered products
results = driver.find_elements(By.XPATH, "//div[@class='products']/div")
count = len(results)
assert count > 0  # Confirm at least one product found

# Add each product to the cart
for result in results:
    result.find_element(By.XPATH, "div/button").click()

# Open cart
driver.find_element(By.CSS_SELECTOR, "img[alt='Cart']").click()

# Proceed to checkout
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

# Calculate sum of product prices
prices = driver.find_elements(By.CSS_SELECTOR, "tr td:nth-child(5) p")
total_sum = 0
for price in prices:
    total_sum += int(price.text)

print(total_sum)

# Verify sum matches total amount displayed
totalAmount = int(driver.find_element(By.CSS_SELECTOR, ".totAmt").text)
assert total_sum == totalAmount

# Apply promo code
driver.find_element(By.CSS_SELECTOR, ".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR, ".promoBtn").click()

# Wait for promo info message to appear
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".promoInfo")))

# Print promo info message
print(driver.find_element(By.CLASS_NAME, "promoInfo").text)


"""
────────────────────────────
Waits in Selenium
────────────────────────────
1. Implicit Wait:
   - Initialized once: driver.implicitly_wait(seconds)
   - Example: driver.implicitly_wait(5)
   - Applies globally to all element searches.
   - Waits up to given time before throwing exception if element not found.

2. Explicit Wait:
   - Use WebDriverWait(driver, timeout) with Expected Conditions.
   - Example:
       wait = WebDriverWait(driver, 10)
       wait.until(expected_conditions.element_to_be_clickable((By.ID, "submit")))
   - Waits for a specific condition before proceeding.

3. Fluent Wait:
   - More configurable explicit wait with polling interval and ignoring exceptions.
   - Example:
       from selenium.webdriver.support.ui import WebDriverWait
       from selenium.webdriver.support import expected_conditions as EC
       from selenium.common.exceptions import NoSuchElementException
       wait = WebDriverWait(driver, 10, poll_frequency=1, ignored_exceptions=[NoSuchElementException])
       wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".myClass")))

Common Expected Conditions:
- presence_of_element_located(locator)
- visibility_of_element_located(locator)
- element_to_be_clickable(locator)
- alert_is_present()

Why use waits?
- To handle dynamic content loading and avoid errors.
- To make tests more stable and reliable.

────────────────────────────
Using python's time.sleep()
────────────────────────────
import time
time.sleep(seconds)    #--> pauses the program for given seconds.

It's a simple way to wait as it pauses to let autocomplete suggestions load but not recommended in Selenium tests
because it always waits full time regardless of page readiness.

"""
