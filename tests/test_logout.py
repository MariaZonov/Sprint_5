from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import locators


class TestLogout:
    def test_successful_logout(self, driver, authorized_user):
        wait = WebDriverWait(driver, 10)
        
        wait.until(EC.element_to_be_clickable(locators.QUIT_BUTTON)).click()
        assert wait.until(EC.invisibility_of_element_located(locators.USER_AVATAR), "User avatar should not be visible after logout")
        assert wait.until(EC.visibility_of_element_located(locators.LOGIN_REGISTER_BUTTON), "Login/Register button should be visible after logout")
        assert wait.until(EC.invisibility_of_element_located(locators.USER_NAME), "User name should not be visible after logout")
