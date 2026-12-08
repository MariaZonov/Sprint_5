import random

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import locators


class TestRegistration:
    def test_successful_registration(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(locators.MAIN_PAGE_URL)
        
        wait.until(EC.element_to_be_clickable(locators.LOGIN_REGISTER_BUTTON)).click()

        wait.until(EC.element_to_be_clickable(locators.NO_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(locators.REPEAT_PASSWORD_INPUT))

        email = f'test{random.randint(1000000000, 9999999999)}@example.com'
        password = f'Test{random.randint(100000, 999999)}!'
        wait.until(EC.element_to_be_clickable(locators.EMAIL_INPUT)).send_keys(email)
        wait.until(EC.element_to_be_clickable(locators.PASSWORD_INPUT)).send_keys(password)
        wait.until(EC.element_to_be_clickable(locators.REPEAT_PASSWORD_INPUT)).send_keys(password)

        wait.until(EC.element_to_be_clickable(locators.CREATE_ACCOUNT_BUTTON)).click()
        avatar = wait.until(EC.visibility_of_element_located(locators.USER_AVATAR), "User avatar not found after registration")
        assert avatar.is_displayed()

        user_name = wait.until(EC.visibility_of_element_located(locators.USER_NAME), "User name not found after registration")
        assert user_name.text == "User."

        assert wait.until(EC.invisibility_of_element_located(locators.CREATE_ACCOUNT_BUTTON))

        assert wait.until(EC.visibility_of_element_located(locators.CREATE_AD_BUTTON))

    def test_registration_with_invalid_email(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(locators.MAIN_PAGE_URL)

        wait.until(EC.element_to_be_clickable(locators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(locators.NO_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(locators.REPEAT_PASSWORD_INPUT))

        email = f'test{random.randint(100000, 999999)}example.com'

        wait.until(EC.element_to_be_clickable(locators.EMAIL_INPUT)).send_keys(email)
        wait.until(EC.element_to_be_clickable(locators.CREATE_ACCOUNT_BUTTON)).click()

        error_message = wait.until(EC.visibility_of_element_located(locators.REGISTRATION_ERROR), "Error message not found for invalid email")
        assert error_message.text == "Ошибка"

        email_class = driver.find_element(*locators.EMAIL_INPUT_BORDER).get_attribute("class")
        assert "input_inputError" in email_class

        password_class = driver.find_element(*locators.PASSWORD_INPUT_BORDER).get_attribute("class")
        assert "input_inputError" in password_class

        repeat_password_class = driver.find_element(*locators.REPEAT_PASSWORD_INPUT_BORDER).get_attribute("class")
        assert "input_inputError" in repeat_password_class

    def test_registration_with_existing_user(self, driver, registered_user):
        wait = WebDriverWait(driver, 10)

        wait.until(EC.element_to_be_clickable(locators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(locators.NO_ACCOUNT_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(locators.REPEAT_PASSWORD_INPUT))

        email, password = registered_user

        wait.until(EC.element_to_be_clickable(locators.EMAIL_INPUT)).send_keys(email)
        wait.until(EC.element_to_be_clickable(locators.PASSWORD_INPUT)).send_keys(password)
        wait.until(EC.element_to_be_clickable(locators.REPEAT_PASSWORD_INPUT)).send_keys(password)
        wait.until(EC.element_to_be_clickable(locators.CREATE_ACCOUNT_BUTTON)).click()

        error_message = wait.until(EC.visibility_of_element_located(locators.REGISTRATION_ERROR), "Error message not found for existing user")
        assert error_message.text == "Ошибка"

        email_class = driver.find_element(*locators.EMAIL_INPUT_BORDER).get_attribute("class")
        assert "input_inputError" in email_class

        password_class = driver.find_element(*locators.PASSWORD_INPUT_BORDER).get_attribute("class")
        assert "input_inputError" in password_class

        repeat_password_class = driver.find_element(*locators.REPEAT_PASSWORD_INPUT_BORDER).get_attribute("class")
        assert "input_inputError" in repeat_password_class


