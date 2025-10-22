from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

#Launch Chrome browser using Selenium WebDriver
driver = webdriver.Chrome()

#Navigate to the practice automation page
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

# -------------------------------
# Checkbox Interaction Section
# -------------------------------

#Locate all checkbox elements on the page using XPath
checkboxes = driver.find_elements(By.XPATH, "//input[@type='checkbox']")

#Print the number of checkboxes found (for debugging/verification)
print(len(checkboxes))

#Iterate over checkboxes and click the one with value="option2"
for checkbox in checkboxes:
    if checkbox.get_attribute("value") == "option2":
        checkbox.click()

        #Assert that the checkbox is selected after clicking
        assert checkbox.is_selected()
        break  # Exit loop once desired checkbox is found and clicked

# -------------------------------
# Radio Button Interaction Section
# -------------------------------

#Find all radio buttons using a CSS selector that targets their class
radiobuttons = driver.find_elements(By.CSS_SELECTOR, ".radioButton")

#Click the third radio button (index 2)
radiobuttons[2].click()

#Assert that the third radio button is selected
assert radiobuttons[2].is_selected()

# ---------------------------------------------
# ✅ Show/Hide Textbox Visibility Toggle Section
# ---------------------------------------------

#Assert that the textbox is initially visible
assert driver.find_element(By.ID, "displayed-text").is_displayed()

#Click the "Hide" button to hide the textbox
driver.find_element(By.ID, "hide-textbox").click()

#Assert that the textbox is no longer visible
assert not driver.find_element(By.ID, "displayed-text").is_displayed()

#Close the browser after test
driver.quit()


"""
────────────────────────────
CHECKBOXES:
────────────────────────────
- Checkboxes allow multiple selections.
- Use `find_elements()` to get all checkbox elements (same type input).
- Use `.click()` to select (or deselect, if allowed).
- Use `.is_selected()` to verify whether the checkbox is checked.
- Use `.get_attribute("value")` to identify a specific checkbox if needed.

Common methods:
    • checkbox.click()            → Selects/deselects the checkbox
    • checkbox.is_selected()      → Returns True if checkbox is selected
    • checkbox.get_attribute("value") → Gets the checkbox's value (to match specific option)

────────────────────────────
RADIO BUTTONS:
────────────────────────────
- Radio buttons allow only one selection in a group.
- Use `find_elements()` to get all radio buttons in a group.
- Use `.click()` to select a specific option.
- Use `.is_selected()` to verify if the desired option is selected.

Common methods:
    • radio.click()               → Selects the radio button
    • radio.is_selected()         → Returns True if this radio button is selected

Note:
Always use assertions or print statements after `.click()` to verify the expected state.
"""
