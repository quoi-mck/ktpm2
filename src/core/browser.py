from selenium import webdriver

class Browser:
    def __init__(self, settings):
        site = settings.get("site", {})
        self.name = str(site.get("browser", "chrome")).lower()
        self.headless = bool(site.get("headless", False))
        self.timeout = int(settings.get("timeouts", {}).get("page_load", 90))

    def start(self):
        if self.name == "chrome":
            options = webdriver.ChromeOptions()
            if self.headless:
                options.add_argument("--headless=new")
            options.add_argument("--window-size=1366,900")
            driver = webdriver.Chrome(options=options)
        elif self.name == "edge":
            options = webdriver.EdgeOptions()
            if self.headless:
                options.add_argument("--headless=new")
            driver = webdriver.Edge(options=options)
        elif self.name == "firefox":
            options = webdriver.FirefoxOptions()
            if self.headless:
                options.add_argument("-headless")
            driver = webdriver.Firefox(options=options)
        else:
            raise ValueError("browser must be chrome, edge or firefox")

        driver.set_page_load_timeout(self.timeout)
        return driver
