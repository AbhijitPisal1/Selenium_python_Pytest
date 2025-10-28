import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

#Launch the Chrome browser
driver = webdriver.Chrome()

#Set an implicit wait of 5 seconds
# This tells Selenium to wait up to 5 seconds while locating elements before throwing an error
driver.implicitly_wait(5)

#Open the shopping website
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")

#Search for products containing "ber" (e.g., Cucumber, Raspberry, etc.)
driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("ber")

#Wait for 2 seconds to allow products to load in the UI
# Note: `time.sleep()` is used here because the product filtering is based on frontend JS,
# and isn't always covered by implicit wait (better replaced with explicit wait in real-world tests)
time.sleep(2)

#Get all product elements displayed as a result of the search
results = driver.find_elements(By.XPATH, "//div[@class='products']/div")  # Returns a list of WebElements
count = len(results)

#Assert that at least one product is found
assert count > 0

#Click "ADD TO CART" button for each product found
for result in results:
    # XPath chaining: within each product <div>, locate the <button> and click it
    result.find_element(By.XPATH, "div/button").click()

#Click on the cart icon to go to the cart page
driver.find_element(By.CSS_SELECTOR, "img[alt='Cart']").click()

#Click the "PROCEED TO CHECKOUT" button
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

#Enter promo code in the input field
driver.find_element(By.CSS_SELECTOR, ".promoCode").send_keys("rahulshettyacademy")

#Click the "Apply" button for promo code
driver.find_element(By.CSS_SELECTOR, ".promoBtn").click()

#Print the promo code application result (e.g., "Code applied ..!")
print(driver.find_element(By.CLASS_NAME, "promoInfo").text)

# Optional: Close the browser at the end of the script
driver.quit()
