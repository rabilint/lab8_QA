from selenium.webdriver.common.by import By


class LoginPage:
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.XPATH, "//input[@id='password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "#login-button")

    def __init__(self, driver, base_url=None):
        self.driver = driver
        self.base_url = base_url

    def open(self, url=None):
        target_url = url or self.base_url
        if not target_url:
            raise ValueError("URL не вказано! Передайте його у open(url) або LoginPage(driver, base_url).")
        self.driver.get(target_url)

    def enter_username(self, username: str):
        element = self.driver.find_element(*self.USERNAME_INPUT)
        element.clear()
        element.send_keys(username)

    def enter_password(self, password: str):
        element = self.driver.find_element(*self.PASSWORD_INPUT)
        element.clear()
        element.send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def do_login(self, username: str, password: str):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
