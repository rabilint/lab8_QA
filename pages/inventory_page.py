from selenium.webdriver.common.by import By


class InventoryPage:
    TITLE = (By.CSS_SELECTOR, "span.title")
    ADD_BACKPACK_BUTTON = (By.ID, "add-to-cart-sauce-labs-backpack")

    def __init__(self, driver):
        self.driver = driver

    def get_title_text(self) -> str:
        return self.driver.find_element(*self.TITLE).text

    def add_backpack_to_cart(self):
        self.driver.find_element(*self.ADD_BACKPACK_BUTTON).click()
