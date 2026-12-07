from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import locators


class TestCreateAd:
    def test_create_ad_without_authorization(self, driver):
        wait = WebDriverWait(driver, 10)
        driver.get(locators.MAIN_PAGE_URL)

        wait.until(EC.element_to_be_clickable(locators.CREATE_AD_BUTTON)).click()

        auth_required_window = wait.until(EC.visibility_of_element_located(locators.AUTH_REQUIRED_MESSAGE))
        assert auth_required_window.text == "Чтобы разместить объявление, авторизуйтесь"

