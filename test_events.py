
from config import BASE_URL
from selenium.webdriver.common.by import By


def test_events_page_opens(driver):
    driver.get(BASE_URL + "/events")

    assert driver.title != ""

    print("PASS: Events page opened")


def test_events_page_has_content(driver):
    driver.get(BASE_URL + "/events")

    assert driver.find_element(By.TAG_NAME, "body").text.strip() != ""

    print("PASS: Events page has content")
