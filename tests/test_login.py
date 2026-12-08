from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import locators


class TestLogin:
    def test_successful_login(self, driver, registered_user):
        email, password = registered_user
        wait = WebDriverWait(driver, 10)

        wait.until(EC.element_to_be_clickable(locators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(locators.EMAIL_INPUT)).send_keys(email)
        wait.until(EC.element_to_be_clickable(locators.PASSWORD_INPUT)).send_keys(password)
        wait.until(EC.element_to_be_clickable(locators.LOGIN_BUTTON)).click()
        avatar = wait.until(EC.visibility_of_element_located(locators.USER_AVATAR), "User avatar not found after login")
        assert avatar.is_displayed()

        user_name = wait.until(EC.visibility_of_element_located(locators.USER_NAME), "User name not found after login")
        assert user_name.text == "User."  
        
        assert wait.until(EC.invisibility_of_element_located(locators.LOGIN_BUTTON))

        assert wait.until(EC.visibility_of_element_located(locators.CREATE_AD_BUTTON))
