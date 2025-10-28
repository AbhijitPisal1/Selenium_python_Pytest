import time
from selenium import webdriver

# Chrome driver setup
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

# Expected product list after search
expectedList = ['Cucumber - 1 Kg', 'Raspberry - 1/4 Kg', 'Strawberry - 1/4 Kg']
actualList = []

#Initialize Chrome browser
driver = webdriver.Chrome()

#Set an implicit wait (applies to all elements)
driver.implicitly_wait(2)

#Navigate to the shopping site
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")

#Enter 'ber' in the search box to filter products
driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("ber")

#Wait for products to filter and load (JS-based delay)
time.sleep(4)  # Not ideal; could be replaced with WebDriverWait + visibility conditions

#Collect all matching product elements
results = driver.find_elements(By.XPATH, "//div[@class='products']/div")
count = len(results)
assert count > 0  # Ensure that at least one product is displayed

#Add each found product to cart and collect its name
for result in results:
    actualList.append(result.find_element(By.XPATH, "h4").text)  # Collect product name
    result.find_element(By.XPATH, "div/button").click()           # Click "Add to Cart"

#Validate the list of displayed products matches the expected list
assert expectedList == actualList

#Click on the cart icon
driver.find_element(By.CSS_SELECTOR, "img[alt='Cart']").click()

#Proceed to checkout
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

#Collect all individual item prices in the cart
prices = driver.find_elements(By.CSS_SELECTOR, "tr td:nth-child(5) p")
sum = 0
for price in prices:
    sum = sum + int(price.text)

#Print and validate that the calculated sum equals the total amount
print(f"Calculated sum of items: {sum}")
totalAmount = int(driver.find_element(By.CSS_SELECTOR, ".totAmt").text)
assert sum == totalAmount  # Ensure cart calculation is correct

#Apply promo code
driver.find_element(By.CSS_SELECTOR, ".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR, ".promoBtn").click()

#Wait until confirmation message is displayed (explicit wait)
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, ".promoInfo")))

#Print promo confirmation text (e.g., "Code applied ..!")
print(driver.find_element(By.CLASS_NAME, "promoInfo").text)

#Validate that discount was applied successfully
discountedAmount = float(driver.find_element(By.CSS_SELECTOR, ".discountAmt").text)
assert totalAmount > discountedAmount  # Ensure a discount was applied

# (Optional) Close browser
driver.quit()
