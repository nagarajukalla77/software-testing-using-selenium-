
from config import BASE_URL
from selenium.webdriver.common.by import By


def test_my_bookings_page_opens(driver):
    driver.get(BASE_URL + "/my-bookings")

    assert driver.title != ""

    print("PASS: My Bookings page opened")


def test_my_bookings_page_has_content(driver):
    driver.get(BASE_URL + "/my-bookings")

    body = driver.find_element(By.TAG_NAME, "body")

    assert body.text.strip() != ""

    print("PASS: My Bookings page has content")
