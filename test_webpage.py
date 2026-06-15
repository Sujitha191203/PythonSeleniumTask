from selenium import webdriver
from selenium.webdriver.common.by import By

def test_positive_login():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")

    assert driver.title == "Swag Labs"
    assert driver.current_url == "https://www.saucedemo.com/"

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    assert "inventory.html" in driver.current_url

    driver.quit()

def test_negative_login():
    driver = webdriver.Chrome()

    driver.get("https://www.saucedemo.com/")

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.ID, "login-button").click()

    error_msg = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text

    assert "Epic sadface" in error_msg

    driver.quit()

