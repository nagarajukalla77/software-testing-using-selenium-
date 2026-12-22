from selenium.webdriver.common.by import By
from config import BASE_URL


def test_login_page_opens(driver):
    driver.get(BASE_URL + "/login")

    assert driver.title != ""

    print("PASS: Login page opened successfully")