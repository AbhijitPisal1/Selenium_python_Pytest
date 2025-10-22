class BrowserUtils:
    def __init__(self, driver):
        self.driver = driver

    def get_Title_of_Page(self):
        return self.driver.title