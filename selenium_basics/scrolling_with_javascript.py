from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Setup Chrome driver (headless for demo)
chrome_options = webdriver.ChromeOptions()
chrome_options.add_argument("headless")
service_obj = Service("/Users/documents/chromedriver")
driver = webdriver.Chrome(service=service_obj, options=chrome_options)
driver.implicitly_wait(2)

driver.get("https://rahulshettyacademy.com/AutomationPractice/")

# 1. Scroll relative to current position: scroll down 300px
driver.execute_script("window.scrollBy(0, 300);")

# 2. Scroll to absolute position: scroll to top-left corner (0,0)
driver.execute_script("window.scrollTo(0, 0);")

# 3. Scroll element into view
element = driver.find_element(By.ID, "mousehover")
driver.execute_script("arguments[0].scrollIntoView(true);", element)

# 4. Scroll a scrollable element vertically by setting scrollTop
scrollable_div = driver.find_element(By.CSS_SELECTOR, ".tableFixHead")  # example scrollable div
driver.execute_script("arguments[0].scrollTop = 150;", scrollable_div)

# 5. Scroll a scrollable element horizontally by setting scrollLeft
driver.execute_script("arguments[0].scrollLeft = 100;", scrollable_div)

# 6. Get current vertical scroll position of the document
current_scroll_pos = driver.execute_script("return document.documentElement.scrollTop;")
print(f"Current vertical scroll position: {current_scroll_pos}")

# 7. Scroll to the bottom of the page
driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")

# 8. Get viewport height (visible area of the page)
viewport_height = driver.execute_script("return document.documentElement.clientHeight;")
print(f"Viewport height: {viewport_height}")

# Optional: Take screenshot after scrolling
driver.get_screenshot_as_file("scrolled_page.png")

driver.quit()


"""
────────────────────────────────────────────────────────
Scrolling in Selenium: Why JavaScript is Used
────────────────────────────────────────────────────────
Selenium does not provide native, high-level APIs for scrolling actions such as scrolling 
by pixels, to the bottom, or inside scrollable elements as selenium interacts with the browser's DOM 
and not the OS-level screen rendering.. Therefore, we use JavaScript via 
`driver.execute_script()` to achieve precise and flexible scroll control.

- Common JavaScript Scrolling Methods:
    • window.scrollBy(x, y)         → Scrolls by an offset relative to the current position
    • window.scrollTo(x, y)         → Scrolls to an absolute page position
    • element.scrollIntoView()      → Scrolls to make a specific element visible in the viewport
    • element.scrollTop             → Used to scroll inside scrollable containers (e.g., divs)

- Alternatives (Limited Use):
    • ActionChains.move_to_element(el)    → Scrolls just enough to bring an element into view
    • send_keys(Keys.PAGE_DOWN)           → Simulates keyboard-based scrolling

- Why JavaScript is Preferred:
    • Full control over scroll behavior (vertical, horizontal, smooth/instant)
    • Works in headless mode
    • Allows scrolling inside custom containers, not just the main window
    • Supports pixel-precise and element-based scrolling

In short, JavaScript scrolls are essential for consistent and reliable automation
— especially on dynamic or modern web applications.
"""
