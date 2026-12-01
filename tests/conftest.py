import pytest
from src.core.settings import read_settings, credentials
from src.core.browser import Browser
from src.core.locator_store import LocatorStore

@pytest.fixture(scope="session")
def settings():
    return read_settings()

@pytest.fixture(scope="session")
def account(settings):
    return credentials(settings)

@pytest.fixture(scope="session")
def locators():
    return LocatorStore()

@pytest.fixture
def driver(settings):
    browser = Browser(settings)
    drv = browser.start()
    yield drv
    drv.quit()
