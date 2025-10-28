from selenium import webdriver
# Import Service to manage ChromeDriver service (optional, if you want to specify driver path or options)
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Initialize Chrome WebDriver (opens a new Chrome browser window)
driver = webdriver.Chrome()

# Navigate to the target URL
driver.get("https://rahulshettyacademy.com/client")

# Click on the "Forgot password?" link to navigate to the password reset form
driver.find_element(By.LINK_TEXT, "Forgot password?").click()

# Locate the email input field within the form and enter the email address
driver.find_element(By.XPATH, "//form/div[1]/input").send_keys("demo@gmail.com")

# Locate the new password input field using CSS selector and enter the new password
driver.find_element(By.CSS_SELECTOR, "form div:nth-child(2) input").send_keys("Hello@1234")

# Locate the confirm password input field by its ID and enter the same password again to confirm
driver.find_element(By.CSS_SELECTOR, "#confirmPassword").send_keys("Hello@1234")

# Click on the "Save New Password" button to submit the form and update the password
driver.find_element(By.XPATH, "//button[text()='Save New Password']").click()

# (Optional) You might want to add driver.quit() at the end to close the browser after the script finishes
