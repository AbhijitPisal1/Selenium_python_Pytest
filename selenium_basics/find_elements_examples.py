import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://rahulshettyacademy.com/dropdownsPractise/")

# Type 'ind' into autosuggest input box to trigger suggestions
driver.find_element(By.ID, "autosuggest").send_keys("ind")

time.sleep(2)  # Wait for suggestions to load (replace with explicit wait if needed)

# Get list of suggested countries displayed
countries = driver.find_elements(By.CSS_SELECTOR, "li[class='ui-menu-item'] a")
print(len(countries))  # Print number of suggestions found

# Loop through suggestions and click "India" when found
for country in countries:
    if country.text == "India":
        country.click()
        break

# Verify the input box value is updated to "India"
# Using get_attribute('value') because input's value attribute updates dynamically
assert driver.find_element(By.ID, "autosuggest").get_attribute("value") == "India"


"""
────────────────────────────────────────────────────────
Selenium find_element / find_elements notes:
────────────────────────────────────────────────────────
Locator Strategies (used with By.<METHOD>):
   - By.ID: Selects element with given id attribute (preferred if unique)
   - By.NAME: Selects element with given name attribute
   - By.CLASS_NAME: Selects element with given class attribute (single class)
   - By.TAG_NAME: Selects element by tag (e.g., "input", "div")
   - By.LINK_TEXT: Selects <a> tag by exact visible link text
   - By.PARTIAL_LINK_TEXT: Selects <a> tag by partial link text
   - By.CSS_SELECTOR: Selects element(s) using CSS selector syntax (very flexible)
   - By.XPATH: Selects element(s) using XPath expression (very powerful, but can be slower)

find_element vs find_elements:
   - find_element: returns the first matching element; throws exception if none found
   - find_elements: returns a list of all matching elements; empty list if none found

────────────────────────────
Using driver.execute_script()
────────────────────────────
What is it?
- This method lets you run JavaScript directly in the browser via Selenium.
- It can return values, manipulate elements, or perform actions that Selenium’s native methods can’t easily do.

Use it when:
- find_element(s) can’t locate elements (e.g., inside shadow DOM, dynamically loaded)
- Need to interact with elements hidden or manipulated by JS
- Need to perform actions like scrolling or JS clicks

Example:
element = driver.execute_script("return document.querySelector('css-selector')")
driver.execute_script("arguments[0].click();", element)

"""
