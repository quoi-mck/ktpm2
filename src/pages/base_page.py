from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BY = {
    "css": By.CSS_SELECTOR,
    "xpath": By.XPATH,
    "id": By.ID,
    "name": By.NAME,
    "class": By.CLASS_NAME,
}

class BasePage:
    def __init__(self, driver, locators):
        self.driver = driver
        self.locators = locators
        self.wait = WebDriverWait(driver, 20)

    def locator(self, group, name):
        kind, value = self.locators.get(group, name)
        return BY[kind], value

    def element(self, group, name):
        return self.wait.until(EC.visibility_of_element_located(self.locator(group, name)))

    def click(self, group, name):
        element = self.element(group, name)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", element
        )
        self.wait.until(EC.element_to_be_clickable(self.locator(group, name))).click()

    def fill(self, group, name, value):
        element = self.element(group, name)
        element.clear()
        element.send_keys(value)

    def url_contains(self, text):
        return text in self.driver.current_url
