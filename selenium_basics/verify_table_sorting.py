from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Initialize an empty list to store veggie names from the browser table
browserSortedVeggies = []

#Launch Chrome browser
driver = webdriver.Chrome()

#Navigate to the offers page
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/offers")

#Click on the column header "Veg/fruit name" to trigger sorting in the table
driver.find_element(By.XPATH, "//span[text()='Veg/fruit name']").click()

#Collect all elements (first column) from the table containing veggie/fruit names
veggieWebElements = driver.find_elements(By.XPATH, "//tr/td[1]")

#Extract text from each element and store in browserSortedVeggies list
for ele in veggieWebElements:
    browserSortedVeggies.append(ele.text)

#Make a copy of the current browser-sorted list (this reflects the table as-is after click)
originalBrowserSortedList = browserSortedVeggies.copy()

#Sort the collected list manually using Python’s built-in sort (A → Z)
browserSortedVeggies.sort()

#Compare the browser's sorted list with Python's sorted list
# Assertion will pass if the browser sorted the column correctly (i.e., ascending order)
assert browserSortedVeggies == originalBrowserSortedList

# Optional cleanup: Close the browser
driver.quit()
