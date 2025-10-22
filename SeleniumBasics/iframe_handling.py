from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service

driver = webdriver.Chrome()
driver.implicitly_wait(2)

driver.get("https://the-internet.herokuapp.com/iframe")

# Switch to iframe by name/id to access the editable content
driver.switch_to.frame("mce_0_ifr")

# Clear the existing text in the editable area before typing
driver.find_element(By.ID, "tinymce").clear()

# Type new text inside the iframe
driver.find_element(By.ID, "tinymce").send_keys("I am able to automate frames")

# Switch back to main page content to interact with elements outside iframe
driver.switch_to.default_content()

# Print heading text on the main page
print(driver.find_element(By.CSS_SELECTOR, "h3").text)


"""
Switching to iframe:

- Use driver.switch_to.frame(frame_reference) to access elements inside an iframe.

Different ways to switch to iframe:

1. By name or ID (string):
   driver.switch_to.frame("frame_name_or_id")

2. By index (integer, zero-based):
   driver.switch_to.frame(0)  # Switches to the first iframe on the page

3. By WebElement:
   iframe_element = driver.find_element(By.TAG_NAME, "iframe")
   driver.switch_to.frame(iframe_element)

--------------------------------------

Loop through all iframes to find and switch to one based on a condition:

    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    for i, frame in enumerate(iframes):
        driver.switch_to.frame(frame)
        # Example condition: check if a specific element exists in this iframe
        if len(driver.find_elements(By.ID, "tinymce")) > 0:
            print(f"Switched to iframe at index {i} with desired element")
            break
        else:
            driver.switch_to.default_content()  # Go back before next iteration

After finishing interactions inside the iframe, use driver.switch_to.default_content() 
to switch back to the main document.

Why switch frames?

- Elements inside iframes are not accessible directly from the main page.
- Selenium needs explicit switch to iframe context to locate or interact with elements inside.

Example:
    driver.switch_to.frame("frame_id")
    # interact with iframe elements
    driver.switch_to.default_content()
"""
