from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Define the input name to be sent into the form
name = "Rahul"

# Initialize the Chrome WebDriver
driver = webdriver.Chrome()

# Navigate to the practice page
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

# Send the name into the text input field
driver.find_element(By.CSS_SELECTOR, "#name").send_keys(name)

# Click the alert button to trigger a JavaScript alert
driver.find_element(By.ID, "alertbtn").click()

# Switch control to the alert popup
alert = driver.switch_to.alert

# Capture the text from the alert
alertText = alert.text
print(alertText)

# Validate the alert text contains the name we entered
assert name in alertText

# Accept the alert (click "OK")
alert.accept()

# If you wanted to dismiss (click "Cancel"), use:
# alert.dismiss()


"""
────────────────────────────
Actions for Prompt alert message
────────────────────────────
driver.find_element(By.ID, "promptbtn").click()  # Button that opens prompt
alert = driver.switch_to.alert
print(alert.text)  # Read the prompt text
alert.send_keys("Some response")
alert.accept()  # or alert.dismiss()
"""