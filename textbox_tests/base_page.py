from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:

    def __init__(self, driver, base_url):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.base_url = base_url

    def open_page(self):
        self.driver.get(self.base_url)


    def find_element(self, locator):
        return self.driver.find_element(*locator)