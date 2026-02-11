from hrmhelper.selenium_helper import SeleniumHelper
from selenium.webdriver.common.by import By

class LoginPage(SeleniumHelper):

    email_web_element = (By.XPATH, "//input[@placeholder='Username']")
    password_element = (By.XPATH, "//input[@placeholder='Password']")
    login_button_element = (By.XPATH, "//button[normalize-space()='Login']")

    def __init__(self, driver):
        super().__init__(driver)

    def login(self, username, password):
        self.web_element_enter(self.email_web_element, username)
        self.web_element_enter(self.password_element, password)
        self.web_element_click(self.login_button_element)
