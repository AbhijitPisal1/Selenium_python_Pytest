from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

#Launch Chrome browser
driver = webdriver.Chrome()

#Set implicit wait to allow elements to load (globally applies to find_element* calls)
driver.implicitly_wait(4)

#Navigate to the Angular practice website
driver.get("https://rahulshettyacademy.com/angularpractice/")

#Click on the "Shop" link to view products
# CSS Selector used here matches any 'a' tag with href containing 'shop'
driver.find_element(By.CSS_SELECTOR, "a[href*='shop']").click()

#Find all product cards on the page
products = driver.find_elements(By.XPATH, "//div[@class='card h-100']")

#Loop through each product and click "Add" if the product is "Blackberry"
for product in products:
    productName = product.find_element(By.XPATH, "div/h4/a").text  # Get product name
    if productName == "Blackberry":
        product.find_element(By.XPATH, "div/button").click()       # Click 'Add to cart'

#Click the cart icon or "Checkout" button to proceed
driver.find_element(By.CSS_SELECTOR, "a[class*='btn-primary']").click()

#Click the final "Checkout" button on the cart page
driver.find_element(By.XPATH, "//button[@class='btn btn-success']").click()

#Enter part of the country name in the country input field
driver.find_element(By.ID, "country").send_keys("ind")

#Wait until the full country suggestion ("India") appears
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.presence_of_element_located((By.LINK_TEXT, "India")))

#Select the "India" option from the suggestions
driver.find_element(By.LINK_TEXT, "India").click()

#Click the checkbox to agree to terms and conditions
driver.find_element(By.XPATH, "//div[@class='checkbox checkbox-primary']").click()

#Click the final submit button to complete the purchase
driver.find_element(By.CSS_SELECTOR, "[type='submit']").click()

#Capture the success message text after form submission
successText = driver.find_element(By.CLASS_NAME, "alert-success").text

#Assert that the success message contains the expected confirmation
assert "Success! Thank you!" in successText

#Close the browser
driver.close()
