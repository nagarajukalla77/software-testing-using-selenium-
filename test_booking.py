
from config import BASE_URL
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_booking_page_loads(driver):

    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)

    booking_link = wait.until(
        EC.element_to_be_clickable(
            (By.LINK_TEXT, "Booking")
        )
    )

    booking_link.click()

    assert "booking" in driver.current_url.lower()

    print("PASS: Booking section opened")


def test_inspect_booking_fields(driver):

    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 20)

    booking_link = wait.until(
        EC.element_to_be_clickable(
            (By.LINK_TEXT, "Booking")
        )
    )

    booking_link.click()

    # Wait for booking section
    wait.until(
        EC.url_contains("#booking")
    )

    # Inspect all input elements
    inputs = driver.find_elements(By.TAG_NAME, "input")

    print("\n--- BOOKING INPUT FIELDS ---")

    for element in inputs:
        print(
            "Type:", element.get_attribute("type"),
            "| ID:", element.get_attribute("id"),
            "| Name:", element.get_attribute("name"),
            "| Placeholder:", element.get_attribute("placeholder")
        )

    # Inspect buttons
    print("\n--- BOOKING BUTTONS ---")

    buttons = driver.find_elements(By.TAG_NAME, "button")

    for button in buttons:
        if button.is_displayed():
            print("Button:", button.text)

    driver.save_screenshot(
        "screenshots/booking_inspection.png"
    )

    print("\nPASS: Booking page inspected")
