
from config import BASE_URL
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def test_homepage_loads(driver):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 15)

    wait.until(
        lambda d: d.find_element(
            By.TAG_NAME, "body"
        ).get_attribute("innerText").strip() != ""
    )

    body = driver.find_element(By.TAG_NAME, "body")

    assert body.get_attribute("innerText").strip() != ""

    print("PASS: Homepage loaded successfully")
    print("Page title:", driver.title)
