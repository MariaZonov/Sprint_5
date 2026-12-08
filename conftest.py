import random
import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import locators


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    yield browser
    browser.quit()


@pytest.fixture
def registered_user(driver):
    # Register a new user before the test
    driver.get(locators.MAIN_PAGE_URL)
    wait = WebDriverWait(driver, 10)
    wait.until(EC.element_to_be_clickable(locators.LOGIN_REGISTER_BUTTON)).click()
    wait.until(EC.element_to_be_clickable(locators.NO_ACCOUNT_BUTTON)).click()
    wait.until(EC.visibility_of_element_located(locators.REPEAT_PASSWORD_INPUT))

    email = f'test{random.randint(1000000000, 9999999999)}@example.com'
    password = f'Test{random.randint(100000, 999999)}!'
    wait.until(EC.element_to_be_clickable(locators.EMAIL_INPUT)).send_keys(email)
    wait.until(EC.element_to_be_clickable(locators.PASSWORD_INPUT)).send_keys(password)
    wait.until(EC.element_to_be_clickable(locators.REPEAT_PASSWORD_INPUT)).send_keys(password)
    wait.until(EC.element_to_be_clickable(locators.CREATE_ACCOUNT_BUTTON)).click()

    wait.until(EC.visibility_of_element_located(locators.USER_AVATAR),"User avatar not found after registration")
    wait.until(EC.visibility_of_element_located(locators.USER_NAME),"User name not found after registration")
    
    wait.until(EC.element_to_be_clickable(locators.QUIT_BUTTON)).click()
    wait.until(EC.invisibility_of_element_located(locators.USER_AVATAR))
    wait.until(EC.element_to_be_clickable(locators.LOGIN_REGISTER_BUTTON))

    return email, password


@pytest.fixture
def authorized_user(driver, registered_user):
    email, password = registered_user
    wait = WebDriverWait(driver, 10)

    wait.until(EC.element_to_be_clickable(locators.LOGIN_REGISTER_BUTTON)).click()
    wait.until(EC.element_to_be_clickable(locators.EMAIL_INPUT)).send_keys(email)
    wait.until(EC.element_to_be_clickable(locators.PASSWORD_INPUT)).send_keys(password)
    wait.until(EC.element_to_be_clickable(locators.LOGIN_BUTTON)).click()
    wait.until(EC.visibility_of_element_located(locators.USER_AVATAR))
    wait.until(EC.visibility_of_element_located(locators.USER_NAME))

