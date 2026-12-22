
from config import BASE_URL
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

os.makedirs("screenshots", exist_ok=True)


def test_contact_form_submission(driver):

    driver.get(BASE_URL)
    wait = WebDriverWait(driver, 20)

    # Fill contact form
    wait.until(
        EC.visibility_of_element_located((By.ID, "name"))
    ).send_keys("Test User")

    driver.find_element(By.ID, "email").send_keys(
        "testuser@example.com"
    )
    driver.find_element(By.ID, "phone").send_keys("9876543210")
    driver.find_element(By.ID, "subject").send_keys(
        "Automation Testing"
    )
    driver.find_element(By.ID, "description").send_keys(
        "Testing contact form using Selenium."
    )

    print("PASS: Form fields filled")

    # Scroll to Submit button
    xpath = "//button[normalize-space()='Submit']"

    submit = wait.until(
        EC.presence_of_element_located((By.XPATH, xpath))
    )

    driver.execute_script("""
        arguments[0].scrollIntoView({
            behavior: 'instant',
            block: 'center'
        });
    """, submit)

    # Locate the button again after scrolling
    submit = wait.until(
        EC.element_to_be_clickable((By.XPATH, xpath))
    )

    # Click
    submit.click()

    print("PASS: Submit button clicked")

    # Save screenshot after clicking
    driver.save_screenshot("screenshots/contact_after_submit.png")

    print("Screenshot saved")

    # Print visible page response for verification
    print("Page response:", driver.find_element(
        By.TAG_NAME, "body"
    ).text[-1000:])
