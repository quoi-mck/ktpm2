from .base_page import BasePage
from .signin_page import SignInPage

class HomePage(BasePage):
    def open(self, url):
        self.driver.get(url.rstrip("/") + "/")
        return self

    def go_to_signin(self):
        self.click("home", "login")
        self.wait.until(lambda d: "/signin" in d.current_url)
        return SignInPage(self.driver, self.locators)
