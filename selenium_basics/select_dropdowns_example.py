from selenium import webdriver

# chrome driver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()

driver.get("https://rahulshettyacademy.com/angularpractice/")

# Enter email using 'name' locator
driver.find_element(By.NAME, "email").send_keys("hello@gmail.com")

# Enter password using 'id' locator
driver.find_element(By.ID, "exampleInputPassword1").send_keys("123456")

# Click on checkbox using 'id'
driver.find_element(By.ID, "exampleCheck1").click()

# Enter name using CSS Selector (input tag with attribute name='name')
driver.find_element(By.CSS_SELECTOR, "input[name='name']").send_keys("Rahul")

# Select radio button using CSS Selector (id of radio input)
driver.find_element(By.CSS_SELECTOR, "#inlineRadio1").click()

# Handle static dropdown using Select class
dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))

# Select option by visible text
dropdown.select_by_visible_text("Female")

# Select option by index (0-based)
dropdown.select_by_index(0)

# Other option: select_by_value() can be used to select by option's value attribute
# dropdown.select_by_value("someValue")

# Click submit button using XPath
driver.find_element(By.XPATH, "//input[@type='submit']").click()

# Capture and print success message after form submission
message = driver.find_element(By.CLASS_NAME, "alert-success").text
print(message)

# Verify the success message contains 'Success'
assert "Success" in message

# Enter text into the third input textbox using XPath with index
driver.find_element(By.XPATH, "(//input[@type='text'])[3]").send_keys("helloagain")

# Clear the same input box
driver.find_element(By.XPATH, "(//input[@type='text'])[3]").clear()


"""
────────────────────────────
Select class & Dropdowns in Selenium:
────────────────────────────
- The Select class is used to handle static dropdowns (i.e., <select> HTML elements with <option> tags).

- Initialization:
    from selenium.webdriver.support.select import Select
    dropdown = Select(driver.find_element(By.ID, "dropdown_id"))

- Common methods:
    dropdown.select_by_visible_text("OptionText")       # Select by visible text
    dropdown.select_by_index(index)                     # Select by zero-based index
    dropdown.select_by_value("value")                   # Select by option's value attribute
    dropdown.deselect_all()                             # Deselect all options (only for multi-select dropdowns)
    dropdown.deselect_by_index(index)                   # Deselect option by index (multi-select only)
    dropdown.deselect_by_value("value")                 # Deselect option by value (multi-select only)
    dropdown.deselect_by_visible_text("OptionText")     # Deselect option by visible text (multi-select only)
    dropdown.options                                    # Returns a list of all option WebElements
    dropdown.all_selected_options                       # Returns list of all selected options (for multi-select)
    dropdown.first_selected_option                      # Returns first selected option WebElement
    dropdown.is_multiple                                # Returns True if <select> has multiple attribut

────────────────────────────
Static vs Dynamic Dropdown
────────────────────────────
- Static Dropdown:
    - Usually represented by <select> and <option> tags.
    - Can be handled easily with Select class.

- Dynamic Dropdown:
    - Not implemented with <select> tags.
    - Options may appear on clicking an input or button, often rendered dynamically.
    - Cannot be handled by Select class.
    - Handling example:
        * Click to open the dropdown list.
        * Use driver.find_elements(By.XPATH or CSS) to get all visible options.
        * Loop through options and click the one matching your choice.

    Example for dynamic dropdown:
        driver.find_element(By.ID, "dropdown_input").click()
        options = driver.find_elements(By.CSS_SELECTOR, "ul.dropdown-menu li")
        for option in options:
            if option.text == "Your Choice":
                option.click()
                break

Summary:
- Use Select class for standard HTML <select> dropdowns.
- For custom/dynamic dropdowns, interact with elements directly via clicks and text matching.

────────────────────────────
Example usage of is_multiple property
────────────────────────────
dropdown = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))

if dropdown.is_multiple:
    print("This dropdown allows multiple selections.")
    # Select multiple options
    dropdown.select_by_index(0)
    dropdown.select_by_index(1)
    # Deselect all options
    dropdown.deselect_all()
else:
    print("This dropdown allows only single selection.")
    # Select single option
    dropdown.select_by_visible_text("Female")
"""
