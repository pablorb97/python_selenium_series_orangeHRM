from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SeleniumHelper:

    def __init__(self, driver):
        self.driver = driver

    def web_element_enter(self, locator, text):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator)).send_keys(text)

    def web_element_click(self, locator):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(locator)).click()
