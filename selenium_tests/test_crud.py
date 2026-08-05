import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

@pytest.fixture
def logged_in_driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()

    driver.get("http://127.0.0.1:8000/accounts/login/")
    time.sleep(1)
    driver.find_element(By.NAME, "username").send_keys("admin")
    driver.find_element(By.NAME, "password").send_keys("itzzshra")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(1)

    assert "My Job Applications" in driver.page_source, "Login failed — check credentials"

    yield driver
    driver.quit()

def js_click(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    time.sleep(0.3)
    driver.execute_script("arguments[0].click();", element)

def test_add_application(logged_in_driver):
    driver = logged_in_driver
    driver.get("http://127.0.0.1:8000/add/")
    time.sleep(1)

    driver.find_element(By.NAME, "company_name").send_keys("Test Automation Co")
    driver.find_element(By.NAME, "role_title").send_keys("QA Engineer")

    date_field = driver.find_element(By.NAME, "applied_date")
    driver.execute_script("arguments[0].value = '2026-08-05';", date_field)

    submit_btn = driver.find_element(By.CSS_SELECTOR, "button.btn-success")
    js_click(driver, submit_btn)
    time.sleep(1)

    assert "Test Automation Co" in driver.page_source

def test_edit_application(logged_in_driver):
    driver = logged_in_driver
    driver.get("http://127.0.0.1:8000/")
    time.sleep(1)

    edit_links = driver.find_elements(By.LINK_TEXT, "Edit")
    assert len(edit_links) > 0, "No applications found to edit"
    js_click(driver, edit_links[0])
    time.sleep(1)

    company_field = driver.find_element(By.NAME, "company_name")
    company_field.clear()
    company_field.send_keys("Updated Company Name")

    submit_btn = driver.find_element(By.CSS_SELECTOR, "button.btn-success")
    js_click(driver, submit_btn)
    time.sleep(1)

    assert "Updated Company Name" in driver.page_source

def test_delete_application(logged_in_driver):
    driver = logged_in_driver
    driver.get("http://127.0.0.1:8000/")
    time.sleep(1)

    delete_links = driver.find_elements(By.LINK_TEXT, "Delete")
    assert len(delete_links) > 0, "No applications found to delete"

    company_being_deleted = delete_links[0].find_element(By.XPATH, "../../..").text
    js_click(driver, delete_links[0])
    time.sleep(1)

    confirm_btn = driver.find_element(By.CSS_SELECTOR, "button.btn-danger")
    js_click(driver, confirm_btn)
    time.sleep(1)

    assert "Delete Application" not in driver.page_source