import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

# Initialize the Chrome WebDriver
driver = webdriver.Chrome()

# Set an implicit wait for element loading
driver.implicitly_wait(4)

# Navigate to the login page
driver.get("https://rahulshettyacademy.com/loginpagePractise/")

# Click on the blinking link that opens a new window
driver.find_element(By.CSS_SELECTOR, ".blinkingText").click()

# Get handles for all open browser windows/tabs
windowsOpened = driver.window_handles

# Switch to the newly opened window (index 1)
driver.switch_to.window(windowsOpened[1])

# Extract the email address (or similar info) from the text element
message = driver.find_element(By.CSS_SELECTOR, ".red").text
var = message.split("at")[1].strip().split(" ")[0]  # Extract string between "at" and the next space

# Close the second window
driver.close()

# Switch back to the original window (index 0)
driver.switch_to.window(windowsOpened[0])

# Fill in the username and password fields with the extracted value
driver.find_element(By.ID, "username").send_keys(var)
driver.find_element(By.ID, "password").send_keys(var)

# Click the sign-in button
driver.find_element(By.CSS_SELECTOR, "#signInBtn").click()

# Explicitly wait for the alert message to appear
wait = WebDriverWait(driver, 10)
wait.until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".alert-danger")))

# Print the alert message text to the console
print(driver.find_element(By.CSS_SELECTOR, ".alert-danger").text)
