from selenium.webdriver.common.by import By

from utils.browserUtils import BrowserUtils


class LoginPage(BrowserUtils):
    def __init__(self, driver):
        # Initialize the parent class (BrowserUtils) with driver to inherit its methods
        super().__init__(driver)
        # Store the driver instance in this class
        self.driver = driver

        # Define locators as tuples: (By.<method>, "selector")
        self.usernameInput = (By.ID, "username")
        self.password = (By.NAME, "password")
        self.signBtn = (By.ID, "signInBtn")

    def login(self, username, password):
        # Use unpacking (*) because find_element expects two separate arguments
        self.driver.find_element(*self.usernameInput).send_keys(username)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.signBtn).click()
