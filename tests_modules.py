from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    driver.get("https://automationintesting.online")

    print("Website Title:", driver.title)

    modules = [
        "Rooms",
        "Booking",
        "Amenities",
        "Location",
        "Contact",
        "Admin"
    ]

    for module in modules:
        elements = driver.find_elements(
            By.XPATH,
            f"//*[contains(translate(normalize-space(.),"
            f"'ABCDEFGHIJKLMNOPQRSTUVWXYZ',"
            f"'abcdefghijklmnopqrstuvwxyz'),"
            f"'{module.lower()}')]"
        )

        print(module, "FOUND" if elements else "NOT FOUND")

finally:
    driver.quit()