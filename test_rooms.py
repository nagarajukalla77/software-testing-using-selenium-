from config import BASE_URL
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


def test_rooms_displayed(driver):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 15)

    rooms = wait.until(
        lambda d: d.find_elements(By.CLASS_NAME, "room-card")
        if d.find_elements(By.CLASS_NAME, "room-card") else False
    )

    assert len(rooms) > 0

    for index, room in enumerate(rooms, start=1):
        assert room.text.strip() != ""
        print(f"PASS: Room {index} has information")


    print("Total rooms:", len(rooms))