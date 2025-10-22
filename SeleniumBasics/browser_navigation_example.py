from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# Uncomment and set path if you want to specify driver executable manually
# Chrome
# service_obj = Service("/Users/documents/chromedriver")
# driver = webdriver.Chrome(service=service_obj)

# Firefox
# service_obj = Service("/Users/documents/geckodriver")
# driver = webdriver.Firefox(service=service_obj)

# Edge
# service_obj = Service("/Users/documents/msedgedriver")
# driver = webdriver.Edge(service=service_obj)

# Initialize Chrome browser
driver = webdriver.Chrome()

# Maximize browser window
driver.maximize_window()

# Open main page and print title and URL
driver.get("https://rahulshettyacademy.com")
print(driver.title)
print(driver.current_url)

# Navigate to Selenium practice page
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")

# Minimize browser window
driver.minimize_window()

# Navigate back to previous page
driver.back()

# Refresh current page
driver.refresh()

# Navigate forward to next page
driver.forward()

# Close current browser window
driver.close()

"""
Note: Unlike Java, Python Selenium WebDriver does NOT have a separate `navigate()` interface.
All navigation methods like back(), forward(), refresh() are called directly on the driver object.
driver.get() is used for loading pages.
"""

