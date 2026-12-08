import random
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


    def test_create_ad_with_authorization(self, driver, authorized_user):
        wait = WebDriverWait(driver, 10)

        wait.until(EC.element_to_be_clickable(locators.CREATE_AD_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(locators.CATEGORY_DROPDOWN)).click()
        wait.until(EC.element_to_be_clickable(locators.CATEGORY_HOBBY_OPTION)).click()

        ad_title = f'Настольная игра {random.randint(100000, 999999)}'

        wait.until(EC.element_to_be_clickable(locators.AD_TITLE_INPUT)).send_keys(ad_title)
        wait.until(EC.element_to_be_clickable(locators.AD_DESCRIPTION_INPUT)).send_keys("Описание настольной игры")
        wait.until(EC.element_to_be_clickable(locators.AD_PRICE_INPUT)).send_keys(f'{random.randint(1000, 9999)}')

        wait.until(EC.element_to_be_clickable(locators.CITY_DROPDOWN)).click()
        wait.until(EC.element_to_be_clickable(locators.CITY_OPTION)).click()

        wait.until(EC.element_to_be_clickable(locators.CONDITION_USED_RADIO)).click()
        wait.until(EC.element_to_be_clickable(locators.PUBLISH_AD_BUTTON)).click()

        wait.until(EC.url_to_be(locators.MAIN_PAGE_URL))

        wait.until(EC.element_to_be_clickable(locators.USER_AVATAR)).click()
        wait.until(EC.visibility_of_element_located(locators.MY_ADS_SECTION))

        ad_titles = []
        ad_cards = wait.until(EC.visibility_of_all_elements_located(locators.AD_CARD_TITLE))
        for ad_card in ad_cards:
            ad_titles.append(ad_card.text)

        assert ad_title in ad_titles, f"Объявление '{ad_title}' не найдено в личном кабинете"