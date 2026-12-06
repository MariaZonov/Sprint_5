import random

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import driver
import locators




class TestRegistration:
    def test_successful_registration(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(locators.MAIN_PAGE_URL)
        # Click on the "Вход и регистрация" button
        wait.until(EC.element_to_be_clickable(locators.LOGIN_REGISTER_BUTTON)).click()

        # Click on the "Нет аккаунта" button
        wait.until(EC.element_to_be_clickable(locators.NO_ACCOUNT_BUTTON)).click()

        # Fill in the registration form
        email = f'test{random.randint(100000, 999999)}@example.com'
        password = f'Test{random.randint(100000, 999999)}!'
        wait.until(EC.element_to_be_clickable(locators.EMAIL_INPUT)).send_keys(email)
        wait.until(EC.element_to_be_clickable(locators.PASSWORD_INPUT)).send_keys(password)
        wait.until(EC.element_to_be_clickable(locators.REPEAT_PASSWORD_INPUT)).send_keys(password)

        wait.until(EC.element_to_be_clickable(locators.CREATE_ACCOUNT_BUTTON)).click()
        avatar = wait.until(EC.visibility_of_element_located(locators.USER_AVATAR),"User avatar not found after registration")
        assert avatar.is_displayed()

        user_name = wait.until(EC.visibility_of_element_located(locators.USER_NAME),"User name not found after registration")
        assert user_name.text == "User."
