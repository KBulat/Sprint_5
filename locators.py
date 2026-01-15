from selenium.webdriver.common.by import By

class RegistrationLocators:
    REGISTRATION_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")

    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    REPEAT_PASSWORD_INPUT = (By.NAME, "submitPassword")

    ERROR_MESSAGE = (By.XPATH, "//span[contains(@class, 'input_span')]")
    EMAIL_WRAPPER = (By.XPATH, "//input[@name='email']/parent::div")
    PASSWORD_WRAPPER = (By.XPATH, "//input[@name='password']/parent::div")
    REPEAT_PASSWORD_WRAPPER = (By.XPATH, "//input[@name='submitPassword']/parent::div")

class HeaderLocators:
    USER_NAME = (By.XPATH, "//h3[@class='profileText name']")
    USER_AVATAR = (By.XPATH, "//button[@class='circleSmall']")
    DOCUMENTATION_LINK = (By.XPATH, "//a[text()='Документация']")

class LoginLocators:
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    REGISTRATION_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выйти']") 

class AdLocators:
    CREATE_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
    MODAL_HEADER = (By.XPATH, "//form[contains(@class, 'popUp_shell')]//h1[@class='h1']")

    AD_NAME_INPUT = (By.NAME, "name")
    AD_DESCRIPTION_INPUT = (By.CSS_SELECTOR, "textarea")
    AD_PRICE_INPUT = (By.NAME, "price")

    CATEGORY_DROPDOWN_BUTTON = (By.CSS_SELECTOR, "input[name='category'] + button")
    CATEGORY_OPTION = (By.XPATH, "//button[.//span[text()='Технологии']]")

    CITY_DROPDOWN_BUTTON = (By.CSS_SELECTOR, "input[name='city'] + button")
    CITY_OPTION = (By.XPATH, "//button[.//span[text()='Казань']]")

    CONDITION_RADIO_NEW = (By.XPATH, "//label[text()='Новый']")
    PUBLISH_BUTTON = (By.XPATH, "//button[text()='Опубликовать']")

    AD_CARD = (By.XPATH, "//h2[text()='Продам OnePlus 8T']/ancestor::div[@class='card']")      
