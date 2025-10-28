from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Initialize Chrome WebDriver
driver = webdriver.Chrome()

# Set an implicit wait (waits for elements to appear before throwing an error)
driver.implicitly_wait(5)

# Maximize the browser window
driver.maximize_window()

# Navigate to the target page
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

# Initialize ActionChains object for advanced user interactions
action = ActionChains(driver)

# Move the mouse to the element to trigger hover (e.g., to reveal dropdown options)
action.move_to_element(driver.find_element(By.ID, "mousehover")).perform()

# After hover, click on the "Reload" link that appears
action.move_to_element(driver.find_element(By.LINK_TEXT, "Reload")).click().perform()

"""
─────────────────────────────────────────────────────────────────────
Selenium ActionChains – Reference Guide for Mouse & Keyboard Actions
─────────────────────────────────────────────────────────────────────

ActionChains is a Selenium class used for performing advanced user interactions
such as mouse movements, clicks, double clicks, right clicks, drag and drop,
keyboard key presses, and more.

Each action must be executed using `.perform()` or `.build().perform()`:

- `.perform()` – Executes a single action immediately.
  Example:
      action.click(driver.find_element(By.XPATH, "//button[@id='submit']")).perform()

- `.build().perform()` – Queues multiple actions and performs them as a sequence.
  Example:
      action.move_to_element(driver.find_element(By.XPATH, "//div[@class='menu']")) \\
            .click(driver.find_element(By.XPATH, "//button[@id='anotherButton']")) \\
            .build().perform()


────────────────────────────
Mouse Interaction Actions
────────────────────────────

1. move_to_element(element)
   → Moves the mouse to the center of the given element.
   Example:
       action.move_to_element(driver.find_element(By.ID, "mousehover")).perform()

2. click(element)
   → Left-clicks on the element or current pointer position.
   Example:
       action.click(driver.find_element(By.ID, "elementID")).perform()

3. double_click(element)
   → Double-clicks the element.
   Example:
       action.double_click(driver.find_element(By.ID, "elementID")).perform()

4. context_click(element)
   → Right-clicks on the element (opens context menu).
   Example:
       action.context_click(driver.find_element(By.ID, "elementID")).perform()

5. click_and_hold(element)
   → Presses and holds the left mouse button.
   Example:
       action.click_and_hold(driver.find_element(By.ID, "elementID")).perform()

6. release()
   → Releases the held mouse button.
   Example:
       action.click_and_hold().move_to_element(another_element).release().perform()

7. drag_and_drop(source, target)
   → Clicks and holds the source element, moves it to the target, and releases.
   Example:
       action.drag_and_drop(source, target).perform()

8. drag_and_drop_by_offset(source, xoffset, yoffset)
   → Drags the element by a given horizontal (x) and vertical (y) offset.
   Example:
       action.drag_and_drop_by_offset(source, 100, 200).perform()

9. move_by_offset(x, y)
   → Moves the mouse from the current position by (x, y) pixels.
   Example:
       action.move_by_offset(50, 100).perform()

10. move_to_element_with_offset(element, x, y)
    → Moves to a specific offset inside an element (relative to top-left).
    Example:
        action.move_to_element_with_offset(driver.find_element(By.ID, "elementID"), 10, 20).perform()


────────────────────────────
Keyboard Interaction Actions
────────────────────────────

11. send_keys("text")
    → Sends keyboard input to the focused element.
    Example:
        action.send_keys("Hello World").perform()

12. key_down(Keys.KEY)
    → Holds down a modifier key (like SHIFT, CTRL).
    Must be used with key_up() to release.
    Example:
        action.key_down(Keys.SHIFT).send_keys("hello").key_up(Keys.SHIFT).perform()

13. key_up(Keys.KEY)
    → Releases a modifier key.
    Example:
        action.key_up(Keys.SHIFT).perform()


────────────────────────────
Combining Multiple Actions
────────────────────────────

You can combine multiple actions into a sequence using `.build().perform()`:

Example: Hover → Click a revealed link
    action.move_to_element(driver.find_element(By.ID, "mousehover")) \\
          .click(driver.find_element(By.LINK_TEXT, "Reload")) \\
          .build().perform()
"""

