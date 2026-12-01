import pytest
from src.pages.home_page import HomePage

def open_login(driver, settings, locators):
    return HomePage(driver, locators).open(settings["site"]["url"]).go_to_signin()

def test_login_with_valid_account(driver, settings, locators, account):
    page = open_login(driver, settings, locators)
    page.login(*account)
    assert "/signin" not in driver.current_url

@pytest.mark.parametrize(
    "email,password",
    [
        ("admin@example.com", "WrongPassword@123"),
        ("unknown_12345@example.com", "Password@123"),
    ],
    ids=["wrong-password", "unknown-email"],
)
def test_login_rejected(driver, settings, locators, email, password):
    page = open_login(driver, settings, locators)
    page.login(email, password)
    assert "/signin" in driver.current_url
    assert page.error_visible()

@pytest.mark.parametrize(
    "email,password",
    [
        ("", "Password@123"),
        ("admin@example.com", ""),
        ("", ""),
        ("invalidemailformat.com", "Password@123"),
        ("user@", "Password@123"),
        ("   ", "Password@123"),
    ],
    ids=["blank-email","blank-password","both-blank","missing-at","missing-domain","spaces"],
)
def test_invalid_form_data(driver, settings, locators, email, password):
    page = open_login(driver, settings, locators)
    page.login(email, password)
    assert "/signin" in driver.current_url

@pytest.mark.parametrize(
    "length",
    [7, 8, 9, 19, 20, 21, 0],
    ids=["7-min-1","8-min","9-min+1","19-max-1","20-max","21-max+1","0-empty"],
)
def test_password_boundary_values(driver, settings, locators, account, length):
    page = open_login(driver, settings, locators)
    password = "a" * length
    page.login(account[0], password)
    assert "/signin" in driver.current_url
