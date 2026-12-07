from selenium.webdriver.common.by import By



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
USER_AVATAR = (By.CLASS_NAME, "circleSmall")
USER_NAME = (By.XPATH, "//h3[text()='User.']")
MAIN_PAGE_URL = "https://qa-desk.education-services.ru/"
QUIT_BUTTON = (By.XPATH, "//button[text()='Выйти']")
CREATE_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
AUTH_REQUIRED_MESSAGE = (By.XPATH, "//h1[text()='Чтобы разместить объявление, авторизуйтесь']")