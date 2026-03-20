from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import LoginLocators, HeaderLocators, AdLocators

class TestCreateAdvertisement:

    def test_create_ad_unauthorized_user_shows_auth_modal(self, driver):
        # Нажать кнопку «Разместить объявление»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdLocators.CREATE_AD_BUTTON)).click()

        # Проверить: отображается модальное окно с заголовком «Чтобы разместить объявление, авторизуйтесь».
        modal = WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdLocators.MODAL_HEADER))
        assert modal.text == "Чтобы разместить объявление, авторизуйтесь"

    def test_create_ad_authorized_user_shows_ad_in_profile(self, driver):
        # Авторизоваться под заранее созданным пользователем
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(LoginLocators.REGISTRATION_BUTTON)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(LoginLocators.EMAIL_INPUT)).send_keys("test200@mail.ru")
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys("wLSFA8vnvQ")

        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(LoginLocators.LOGIN_BUTTON)).click()
        
        # Ожидание успешного логина
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_AVATAR))
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_NAME))
        
        # Нажать кнопку «Разместить объявление»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdLocators.CREATE_AD_BUTTON)).click()
        
        # Заполнить все поля формы: «Название», «Описание товара», «Стоимость»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdLocators.AD_NAME_INPUT)).send_keys("Продам OnePlus 8T")
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdLocators.AD_DESCRIPTION_INPUT)).send_keys("В идеальном состоянии. Торг уместен")
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdLocators.AD_PRICE_INPUT)).send_keys("15000")
       
        # Выбрать из Dropdown «Категорию»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdLocators.CATEGORY_DROPDOWN_BUTTON)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdLocators.CATEGORY_OPTION)).click()
       
        # Выбрать из Dropdown «Город»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdLocators.CITY_DROPDOWN_BUTTON)).click()
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdLocators.CITY_OPTION)).click()
        
        # Выбрать RabioButton «Состояние товара»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdLocators.CONDITION_RADIO_NEW)).click()
        
        # Нажать кнопку «Опубликовать»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AdLocators.PUBLISH_BUTTON)).click()
        WebDriverWait(driver, 10).until(expected_conditions.url_to_be("https://qa-desk.stand.praktikum-services.ru/"))
        
        # Перейти в профиль пользователя
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(HeaderLocators.USER_AVATAR)).click()
        
        # Проверить: в блоке «Мои объявления» отображается созданное объявление
        card = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(AdLocators.AD_CARD))
        assert card.is_displayed()
