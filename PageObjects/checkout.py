from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from utils.browserUtils import BrowserUtils


class CheckoutPage(BrowserUtils):

    def __init__(self, driver):
        # Constructor is initializing the CheckoutPage object with the WebDriver instance.
        # It assigns the driver to an instance variable for use in other methods.
        self.driver = driver

        # super().__init__(driver) calls the constructor of the parent class (BrowserUtils).
        # This ensures that the parent class is properly initialized with the driver,
        # enabling CheckoutPage to inherit and use any methods or properties from BrowserUtils.
        super().__init__(driver)

        # Locators for elements on the checkout page stored as tuples (By.<method>, selector)
        self.checkout_btn = (By.XPATH, "//button[@class='btn btn-success']")
        self.country_input = (By.ID, "country")
        self.country_option = (By.LINK_TEXT, "India")
        self.checkbox = (By.XPATH, "//div[@class='checkbox checkbox-primary']")
        self.submit = (By.CSS_SELECTOR, "[type='submit']")
        self.successMsg = (By.CLASS_NAME, "alert-success")

    def proceed_to_checkout_Order(self):
        # The * operator unpacks the tuple locator into separate arguments for find_element
        # So `*self.checkout_btn` becomes `By.XPATH, "//button[@class='btn btn-success']"`
        self.driver.find_element(*self.checkout_btn).click()

    def enter_delivery_Address(self, countryName):
        # Enter the country name in the input field
        self.driver.find_element(*self.country_input).send_keys(countryName)

        # Explicit wait until the country option "India" is present in the suggestions list
        wait = WebDriverWait(self.driver, 10)
        wait.until(expected_conditions.presence_of_element_located(self.country_option))

        # Select the country from the dropdown suggestions
        self.driver.find_element(*self.country_option).click()

        # Click the terms and conditions checkbox
        self.driver.find_element(*self.checkbox).click()

        # Click the submit button to finalize the order
        self.driver.find_element(*self.submit).click()

    def validate_order(self):
        # Get the success message text after order submission
        successText = self.driver.find_element(*self.successMsg).text

        # Assert the success message contains the expected text
        assert "Success! Thank you!" in successText
