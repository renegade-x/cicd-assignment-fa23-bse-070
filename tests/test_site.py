import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = os.environ.get("BASE_URL", "http://localhost:8090")
EXPECTED_ROLL = "FA23-BSE-070"

@pytest.fixture
def driver():
    options = Options()
    options.binary_location = "/usr/bin/chromium"
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,800")
    options.add_argument("--user-data-dir=/tmp/chrome-profile")
    drv = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=options)
    yield drv
    drv.quit()

def test_page_title_contains_roll_number(driver):
    driver.get(BASE_URL)
    assert EXPECTED_ROLL in driver.title

def test_main_heading(driver):
    driver.get(BASE_URL)
    heading = driver.find_element(By.ID, "page-heading")
    assert heading.text == "Automated CI/CD Web Portal"

def test_status_button_click(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "status-btn").click()
    WebDriverWait(driver, 5).until(
        EC.text_to_be_present_in_element((By.ID, "status-msg"), "Active and Verified")
    )
    assert driver.find_element(By.ID, "status-msg").text == "Pipeline status: Active and Verified!"

def test_textbox_submit_and_screenshot(driver):
    driver.get(BASE_URL)
    sample_text = "Hello from Selenium CI/CD"
    input_box = driver.find_element(By.ID, "note-input")
    input_box.send_keys(sample_text)
    driver.find_element(By.ID, "submit-btn").click()
    WebDriverWait(driver, 5).until(
        EC.text_to_be_present_in_element((By.ID, "note-output"), sample_text)
    )
    assert driver.find_element(By.ID, "note-output").text == sample_text
    driver.save_screenshot("screenshot.png")
