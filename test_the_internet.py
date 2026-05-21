from selenium import webdriver 
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pytest
import time 


# def test_automation():
#     service = ChromeService(ChromeDriverManager().install())
#     driver = webdriver.Chrome(service=service)

#     driver.get("https://the-internet.herokuapp.com/")

#     import time 
#     time.sleep(10)

#     driver.quit()

# Scenario: User Buka web the Internet
# Given: Web URL
# When: User open the URL
# Then: The h1 must show "Welcome to the-internet"

# def test_get_element():
#     service = ChromeService(ChromeDriverManager().install())
#     driver = webdriver.Chrome(service=service)

#     driver.get("https://the-internet.herokuapp.com/")

#     heading = driver.find_element(By.TAG_NAME, "h1").text
#     assert heading == "Welcome to the-internt"

#     time.sleep(5)

#     driver.quit()

@pytest.fixture
def driver():
    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()

    yield driver

    driver.quit()


# Scenario 1: Username benar, password benar
# Given: User berada di halaman login
# When: User memasukkan username benar dan password benar
# Then: User berhasil login ke secure area

def test_login_username_benar_password_benar(driver):
    driver.get("https://the-internet.herokuapp.com/login")

    username_input = driver.find_element(By.ID, "username")
    password_input = driver.find_element(By.ID, "password")
    login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

    username_input.send_keys("tomsmith")
    password_input.send_keys("SuperSecretPassword!")
    login_button.click()

    flash_message = driver.find_element(By.ID, "flash").text

    assert "You logged into a secure area!" in flash_message

    time.sleep(3)


# Scenario 2: Username salah, password benar
# Given: User berada di halaman login
# When: User memasukkan username salah dan password benar
# Then: User gagal login dan muncul pesan error username invalid

def test_login_username_salah_password_benar(driver):
    driver.get("https://the-internet.herokuapp.com/login")

    username_input = driver.find_element(By.ID, "username")
    password_input = driver.find_element(By.ID, "password")
    login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

    username_input.send_keys("username_salah")
    password_input.send_keys("SuperSecretPassword!")
    login_button.click()

    flash_message = driver.find_element(By.ID, "flash").text

    assert "Your username is invalid!" in flash_message

    time.sleep(3)