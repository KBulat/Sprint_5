import random

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import RegistrationLocators, HeaderLocators

class TestRegistration:
    
    def test_registration_valid_credentials_avatar_displayed(self, driver):
        # Нажать кнопку «Вход и регистрация»
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(RegistrationLocators.REGISTRATION_BUTTON)).click()
        
        # Нажать кнопку «Нет аккаунта»
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(RegistrationLocators.NO_ACCOUNT_BUTTON)).click()

        # Заполнить все поля формы регистрации и нажать кнопку «Создать аккаунт»
        random_email = f"User_{random.randint(10000, 99999)}@gmail.com"
        driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys(random_email)

        driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys("Pa$$w0rd789!")
        driver.find_element(*RegistrationLocators.REPEAT_PASSWORD_INPUT).send_keys("Pa$$w0rd789!")

        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(RegistrationLocators.CREATE_ACCOUNT_BUTTON)).click()
        
        # Добавить ожидание загрузки страницы
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_NAME))
        
        # Сделать клик по ссылке в футере, которая ведёт на главный экран. Добавляю данный шаг, т.к после успешного логина в URL всё ещё отображается «/regiatration»
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(HeaderLocators.DOCUMENTATION_LINK)).click()
        assert driver.current_url == "https://qa-desk.stand.praktikum-services.ru/"
        
        element = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_NAME))
        assert element.text == 'User.'

        userpic = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_AVATAR))
        assert userpic.is_displayed()
    
    def test_registration_invalid_email_shows_error_message(self, driver):
        # Нажать кнопку «Вход и регистрация»
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(RegistrationLocators.REGISTRATION_BUTTON)).click()
        
        # Нажать кнопку «Нет аккаунта»
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(RegistrationLocators.NO_ACCOUNT_BUTTON)).click()

        # Заполнить поле Email формы регистрации и нажать кнопку «Создать аккаунт»
        driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys("invalid_email")
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(RegistrationLocators.CREATE_ACCOUNT_BUTTON)).click()

        # Проверка: под полем Email отображается сообщение «Ошибка».
        element = WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegistrationLocators.ERROR_MESSAGE))
        assert element.text == "Ошибка"
        
        # Проверка: обёртки полей содержат класс ошибки (выделены красным)
        email_wrapper = WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegistrationLocators.EMAIL_WRAPPER))
        password_wrapper = WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegistrationLocators.PASSWORD_WRAPPER))
        repeat_password_wrapper = WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegistrationLocators.REPEAT_PASSWORD_WRAPPER))

        assert 'input_inputError' in email_wrapper.get_attribute("class")
        assert 'input_inputError' in password_wrapper.get_attribute("class")
        assert 'input_inputError' in repeat_password_wrapper.get_attribute("class")

    def test_registration_exisiting_user_shows_error_message(self, driver):
        # Нажать кнопку «Вход и регистрация»
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(RegistrationLocators.REGISTRATION_BUTTON)).click()
        
        # Нажать кнопку «Нет аккаунта»
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(RegistrationLocators.NO_ACCOUNT_BUTTON)).click()

        # Заполнить все поля формы регистрации данными уже существующего в системе пользователя
        driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys("test100@mail.ru")
        driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys("wLSFA8vnvQ")
        driver.find_element(*RegistrationLocators.REPEAT_PASSWORD_INPUT).send_keys("wLSFA8vnvQ")

        # Нажать кнопку «Создать аккаунт»
        driver.find_element(*RegistrationLocators.CREATE_ACCOUNT_BUTTON).click()
        
        # Проверка: под полем Email отображается сообщение «Ошибка».
        element = WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegistrationLocators.ERROR_MESSAGE))
        assert element.text == "Ошибка"
        
        # Проверка: обёртки полей содержат класс ошибки (выделены красным)
        email_wrapper = WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegistrationLocators.EMAIL_WRAPPER))
        password_wrapper = WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegistrationLocators.PASSWORD_WRAPPER))
        repeat_password_wrapper = WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegistrationLocators.REPEAT_PASSWORD_WRAPPER))

        assert 'input_inputError' in email_wrapper.get_attribute("class")
        assert 'input_inputError' in password_wrapper.get_attribute("class")
        assert 'input_inputError' in repeat_password_wrapper.get_attribute("class")
