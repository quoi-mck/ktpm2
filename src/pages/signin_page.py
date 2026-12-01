from .base_page import BasePage

class SignInPage(BasePage):
    def enter_email(self, value):
        self.fill("signin", "email", value)
        return self

    def enter_password(self, value):
        self.fill("signin", "password", value)
        return self

    def submit(self):
        self.click("signin", "submit")
        return self

    def login(self, email, password):
        return self.enter_email(email).enter_password(password).submit()

    def error_visible(self):
        try:
            self.element("signin", "error")
            return True
        except Exception:
            return False

    def logout(self):
        self.click("signin", "logout")
        return self

    def login_page_visible(self):
        try:
            self.element("signin", "email")
            return True
        except Exception:
            return False
