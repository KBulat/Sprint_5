from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import LoginLocators, HeaderLocators



class TestLogin:

    def test_login_valid_credentials_avatar_displayed(self, driver):
        # Нажать кнопку «Вход и регистрация»
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(LoginLocators.REGISTRATION_BUTTON)).click()

        # Заполнить все поля формы авторизации и нажать кнопку «Войти»      
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(LoginLocators.EMAIL_INPUT)).send_keys("test100@mail.ru")
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(LoginLocators.PASSWORD_INPUT)).send_keys("wLSFA8vnvQ")
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(LoginLocators.LOGIN_BUTTON)).click()

        # Ожидание успешного логина
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_NAME))

        # Сделать клик по ссылке в футере, которая ведёт на главный экран. Добавляю данный шаг, т.к после успешного логина в URL всё ещё отображается «/login»
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(HeaderLocators.DOCUMENTATION_LINK)).click()
        assert driver.current_url == "https://qa-desk.stand.praktikum-services.ru/"

        userpic = WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_AVATAR))
        assert userpic.is_displayed()
        
        username = WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(HeaderLocators.USER_NAME))
        assert username.text == 'User.'
        
    def test_logout_authorized_user_login_button_displayed(self, driver):
        # Авторизоваться под заранее созданным пользователем
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(LoginLocators.REGISTRATION_BUTTON)).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginLocators.EMAIL_INPUT)).send_keys("test100@mail.ru")
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginLocators.PASSWORD_INPUT)).send_keys("wLSFA8vnvQ")
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(LoginLocators.LOGIN_BUTTON)).click()
        WebDriverWait(driver, 3).until(expected_conditions.presence_of_element_located(HeaderLocators.USER_AVATAR))
        
        # Нажать кнопку «Выйти»
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginLocators.LOGOUT_BUTTON)).click()

        # Проверить: аватар пользователя и имя User больше не отображается в правом верхнем углу около кнопки «Разместить объявление», там теперь отображается кнопка «Вход и регистрация»
        userpic_invisible = WebDriverWait(driver, 3).until(expected_conditions.invisibility_of_element(HeaderLocators.USER_AVATAR))
        username_invisible = WebDriverWait(driver, 3).until(expected_conditions.invisibility_of_element(HeaderLocators.USER_NAME))
        assert userpic_invisible
        assert username_invisible

        assert driver.find_element(*LoginLocators.REGISTRATION_BUTTON).is_displayed()
