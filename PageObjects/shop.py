from selenium.webdriver.common.by import By

from utils.browserUtils import BrowserUtils


class ShopPage(BrowserUtils):

    def __init__(self, driver):
        # Store the WebDriver instance for this page object
        self.driver = driver

        # Initialize the parent BrowserUtils class with driver to inherit its utilities
        super().__init__(driver)

        # Define locators as tuples (By.<method>, selector)
        self.shopLink = (By.CSS_SELECTOR, "a[href*='shop']")
        self.productCards = (By.XPATH, "//div[@class='card h-100']")
        self.checkoutBtn = (By.CSS_SELECTOR, "a[class*='btn-primary']")

    def add_product_to_cart(self, product_name):
        # Click the "Shop" link to open the products page
        self.driver.find_element(*self.shopLink).click()

        # Find all product card elements on the shop page
        products = self.driver.find_elements(*self.productCards)

        # Loop through each product card to find the matching product name
        for product in products:
            productName = product.find_element(By.XPATH, "div/h4/a").text

            # If product matches the given product_name, click the "Add" button
            if productName == product_name:
                product.find_element(By.XPATH, "div/button").click()

    def go_to_cart(self):
        # Click on the checkout button (cart icon) to go to the cart page
        self.driver.find_element(*self.checkoutBtn).click()
