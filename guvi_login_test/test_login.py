import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://www.guvi.in/"
LOGIN_URL = "https://www.guvi.in/sign-in/"

VALID_USERNAME = "yashkamdar88@gmail.com"
VALID_PASSWORD = "Yashkamdar@9"

INVALID_USERNAME = "wrong@gmail.com"
INVALID_PASSWORD = "wrongpass"


def test_login_button_url(driver):
    driver.get(BASE_URL)

    login_button = driver.find_element(By.ID, "login-btn")
    login_button.click()
    time.sleep(5)

    assert  LOGIN_URL in driver.current_url

def test_username_password_fields_visible(driver):
    driver.get(LOGIN_URL)

    username = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "email"))
    )
    password = driver.find_element(By.ID, "password")

    assert username.is_displayed() and username.is_enabled()
    assert password.is_displayed() and password.is_enabled()

def test_positive_login(driver):
    driver.get(LOGIN_URL)

    driver.find_element(By.ID, "email").send_keys(VALID_USERNAME)
    driver.find_element(By.ID, "password").send_keys(VALID_PASSWORD)
    driver.find_element(By.ID, "login-btn").click()

    time.sleep(5)
    assert "courses" in driver.current_url.lower() or "dashboard" in driver.current_url.lower()

def test_negative_login(driver):
    driver.get(LOGIN_URL)

    driver.find_element(By.ID, "email").send_keys(INVALID_USERNAME)
    driver.find_element(By.ID, "password").send_keys(INVALID_PASSWORD)
    driver.find_element(By.ID, "login-btn").click()

    error_msg = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "invalid-feedback"))
    )
    assert error_msg.is_displayed()
