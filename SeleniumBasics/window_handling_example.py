from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.service import Service  # Optional if using Firefox, not needed for Chrome

# Initialize Chrome WebDriver
driver = webdriver.Chrome()

# Implicit wait (waits up to 2 seconds for elements to appear before throwing an error)
driver.implicitly_wait(2)

# Navigate to the page with multiple window support
driver.get("https://the-internet.herokuapp.com/windows")

# Click the link that opens a new window
driver.find_element(By.LINK_TEXT, "Click Here").click()

# Get all window handles (original + new)
windowsOpened = driver.window_handles

# Switch to the newly opened window (second in the list)
driver.switch_to.window(windowsOpened[1])

# Print the heading text in the new window
print(driver.find_element(By.TAG_NAME, "h3").text)  # Should be "New Window"

# Close the new window
driver.close()

# Switch back to the original window
driver.switch_to.window(windowsOpened[0])

# Validate the heading of the original window
assert "Opening a new window" == driver.find_element(By.TAG_NAME, "h3").text

"""
────────────────────────────
Additional tips for window handling:
────────────────────────────
- Switch windows by looping through handles and checking title/url:
  for h in driver.window_handles:
      driver.switch_to.window(h)
      if "New Window" in driver.title:
          break

- Close specific windows by looping and checking title/url.

- driver.close() closes current window; driver.quit() closes all windows and ends session.

- Use explicit wait for new windows:
  WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))

- Get current window handle:
  current = driver.current_window_handle
"""
