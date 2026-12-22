
from config import BASE_URL
from selenium.webdriver.common.by import By


def test_event_details_page_opens(driver):
    event_id = "1"

    driver.get(BASE_URL + "/events/" + event_id)

    assert driver.title != ""

    print("PASS: Event details page opened")


def test_event_details_has_content(driver):
    event_id = "1"

    driver.get(BASE_URL + "/events/" + event_id)

    body = driver.find_element(By.TAG_NAME, "body")

    assert body.text.strip() != ""

    print("PASS: Event details page has content")
