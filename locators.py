from selenium.webdriver.common.by import By

# URL
MAIN_PAGE_URL = "https://qa-desk.education-services.ru/"

# Login and registration locators
LOGIN_REGISTER_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")
EMAIL_INPUT = (By.NAME, "email")
EMAIL_INPUT_BORDER = (By.XPATH, "//input[@name='email']/parent::div")
REGISTRATION_ERROR = (By.XPATH, "//span[text()='Ошибка']")
CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")
REPEAT_PASSWORD_INPUT = (By.NAME, "submitPassword")
PASSWORD_INPUT_BORDER = (By.XPATH, "//input[@name='password']/parent::div")
REPEAT_PASSWORD_INPUT_BORDER = (By.XPATH, "//input[@name='submitPassword']/parent::div")
PASSWORD_INPUT = (By.NAME, "password")

# User locators
USER_AVATAR = (By.CLASS_NAME, "circleSmall")
USER_NAME = (By.XPATH, "//h3[text()='User.']")

# Logout locator
QUIT_BUTTON = (By.XPATH, "//button[text()='Выйти']")

# Create ad locators
CREATE_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
AUTH_REQUIRED_MESSAGE = (By.XPATH, "//h1[text()='Чтобы разместить объявление, авторизуйтесь']")
AD_TITLE_INPUT = (By.NAME, "name")
AD_DESCRIPTION_INPUT = (By.XPATH, "//textarea[@name='description']")
AD_PRICE_INPUT = (By.NAME, "price")
CATEGORY_DROPDOWN = (By.XPATH, "//input[@name='category']/parent::div/button")
CATEGORY_HOBBY_OPTION = (By.XPATH, "//span[text()='Хобби']")
CITY_DROPDOWN = (By.XPATH, "//input[@name='city']/parent::div/button")
CITY_OPTION = (By.XPATH, "//span[text()='Санкт-Петербург']/parent::button")
CONDITION_USED_RADIO = (By.XPATH, "//input[@value='Б/У']/parent::div/div")
PUBLISH_AD_BUTTON = (By.XPATH, "//button[text()='Опубликовать']")

# My ads locators
MY_ADS_SECTION = (By.XPATH, "//h1[text()='Мои объявления']")
AD_CARD_TITLE = (By.XPATH, "//h1[text()='Мои объявления']/parent::div//div[@class='about']/h2")