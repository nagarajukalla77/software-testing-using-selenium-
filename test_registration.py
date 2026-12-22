from config import BASE_URL
from selenium.webdriver.common.by import By


def test_registration_page_opens(driver):
    driver.get(BASE_URL + "/register")

    assert driver.title != ""

    print("PASS: Registration page opened")