# запуск теста с отчетом
# pytest old_test_text_box/test_one_page_text_box.py::test_box_tc_00_02_03_05 --alluredir=allure-results --clean-alluredir
# allure serve allure-results
# Если хочешь запускать тесты из PyCharm, добавь в Run → Edit Configurations → Additional Arguments:
# --alluredir=allure-results --clean-alluredir

import pytest
import allure
from login_page_locators import LoginPageLocators
from  login_page_data import LoginPageData

class TestLogin:
    @allure.feature('Тестирование UI Login page')
    @allure.story('Заходим на сттраницу')
    @allure.title('Открытие формы')
    def test_open_page_login(self, login_page):
        with allure.step('Находим нужные элементы'):
            login_field = login_page.find_element(LoginPageLocators.LOGIN_TEXT_UI)
            password_field = login_page.find_element(LoginPageLocators.PASSWORD_TEXT_UI)
        with allure.step('Проверяем наличие элементов на странице'):
            # Проверяем, что поле Login отображается на странице
            assert login_page.find_element(LoginPageLocators.LOGIN_INPUT).is_displayed()
            # Проверяем, что поле Password отображается на странице
            assert login_page.find_element(LoginPageLocators.PASSWORD_INPUT).is_displayed()
            # Проверяем, что кнопка Submit отображается на странице
            assert login_page.find_element(LoginPageLocators.SUBMIT_BUTTON).is_displayed()
        with allure.step('Сверяем фактический результат пременных с теми что есть'):
            assert login_field.text == LoginPageData.LOGIN_TEXT_UI
            assert password_field.text == LoginPageData.PASSWORD_TEXT_UI

    @allure.feature('Тестирование UI Login page')
    @allure.story('Авторизация')
    @allure.title('Приветственное парсонализированное сообщение')
    def test_login_page(self, login_page):
        with allure.step('Находим нужные элементы'):
            login_field = login_page.find_element(LoginPageLocators.LOGIN_INPUT)
            password_field = login_page.find_element(LoginPageLocators.PASSWORD_INPUT)
            login_field.send_keys(LoginPageData.LOGIN_TRUE)
            password_field.send_keys(LoginPageData.PASSWORD_TRUE)
            login_button = login_page.find_element(LoginPageLocators.SUBMIT_BUTTON)
            login_button.click()
            welcome_massage = login_page.find_element(LoginPageLocators.WELCOME_MESSAGE)
        with allure.step('Сверяем фактический результат пременных с теми что есть'):
            assert welcome_massage.text == LoginPageData.WELCOME_USER_TRUE


    @pytest.mark.parametrize(
        'login, password, err_message',
        [
            ('user1_fail', 'password1', 'Wrong login or password'),
            ('user1', 'password1_fail', 'Wrong login or password'),
            ('user1_fail', 'password1_fail', 'Wrong login or password')
        ]
    )
    @allure.feature('Тестирование UI Login page')
    @allure.story('Авторизация')
    @allure.title('Некорректные учетные данные')
    def test_login_with_invalid_credentials(self,login_page,login,password,err_message):
        with allure.step('Воводим некорректные данные'):
            login_field = login_page.find_element(LoginPageLocators.LOGIN_INPUT)
            password_field = login_page.find_element(LoginPageLocators.PASSWORD_INPUT)
            login_field.send_keys(login)
            password_field.send_keys(password)
            login_button = login_page.find_element(LoginPageLocators.SUBMIT_BUTTON)
            login_button.click()
        with allure.step('Получаем сообщение об ошибке'):
            error_message = login_page.find_element(LoginPageLocators.ERROR_MESSAGE).text
        with allure.step('Свереяем сообщение с эталоннным'):
            assert error_message == err_message

    @pytest.mark.parametrize(
        'login, password, err_message',
        [
            ('', '', 'Login and password are required (minimum 3 and 6 characters)'),
            ('', 'password1', 'Login is required (minimum 3 characters)'),
            ('user1', '', 'Password is required (minimum 6 characters)'),
        ]
    )
    @allure.feature('Тестирование UI Login page')
    @allure.story('Авторизация')
    @allure.title('Пустые поля в авторизации при вводе')
    def test_login_with_empty_fields(self,login_page, login, password, err_message):
        with allure.step('Воводим некорректные данные'):
            login_field = login_page.find_element(LoginPageLocators.LOGIN_INPUT)
            password_field = login_page.find_element(LoginPageLocators.PASSWORD_INPUT)
            login_field.send_keys(login)
            password_field.send_keys(password)
            login_button = login_page.find_element(LoginPageLocators.SUBMIT_BUTTON)
            login_button.click()
        with allure.step('Получаем сообщение об ошибке'):
            error_message = login_page.find_element(LoginPageLocators.ERROR_MESSAGE).text
        with allure.step('Свереяем сообщение с эталоннным'):
            assert error_message == err_message

    @pytest.mark.parametrize(
        'login, password, err_message',
        [
            ('user 1', 'password1', 'Wrong login or password'),
            ('user1', 'pas swo rd1', 'Wrong login or password'),
        ]
    )
    @allure.feature('Тестирование UI Login page')
    @allure.story('Авторизация')
    @allure.title('Некоректные данные и пробелы')
    def test_login_with_invalid_input_format(self,login_page, login, password, err_message):
        with allure.step('Воводим некорректные данные'):
            login_field = login_page.find_element(LoginPageLocators.LOGIN_INPUT)
            password_field = login_page.find_element(LoginPageLocators.PASSWORD_INPUT)
            login_field.send_keys(login)
            password_field.send_keys(password)
            login_button = login_page.find_element(LoginPageLocators.SUBMIT_BUTTON)
            login_button.click()
        with allure.step('Получаем сообщение об ошибке'):
            error_message = login_page.find_element(LoginPageLocators.ERROR_MESSAGE).text
        with allure.step('Свереяем сообщение с эталоннным'):
            assert error_message == err_message

    @pytest.mark.parametrize(
        'login, password, err_message',
        [
            ('user 1', 'password1', 'Wrong login or password'),
            ('user1', 'pas swo rd1', 'Wrong login or password'),
            ('user1', '', 'Password is required (minimum 6 characters)'),
        ]
    )
    @allure.feature('Пример просто упавшего теста')
    @allure.story('Пример просто упавшего теста')
    @allure.title('Пример просто упавшего теста')
    def test_bad_fail(self, login_page, login, password, err_message):
        with allure.step('Воводим некорректные данные'):
            login_field = login_page.find_element(LoginPageLocators.LOGIN_INPUT)
            password_field = login_page.find_element(LoginPageLocators.PASSWORD_INPUT)
            login_field.send_keys(login)
            password_field.send_keys(password)
            login_button = login_page.find_element(LoginPageLocators.SUBMIT_BUTTON)
            login_button.click()
        with allure.step('Получаем сообщение об ошибке'):
            error_message = login_page.find_element(LoginPageLocators.ERROR_MESSAGE).text
        with allure.step('Свереяем сообщение с эталоннным'):
            assert error_message == 'mock'

    def test_login_logout_and_login_again(self,login_page):
        with allure.step('Авторизуемся правильно'):
            login_field = login_page.find_element(LoginPageLocators.LOGIN_INPUT)
            password_field = login_page.find_element(LoginPageLocators.PASSWORD_INPUT)
            login_field.send_keys(LoginPageData.LOGIN_TRUE)
            password_field.send_keys(LoginPageData.PASSWORD_TRUE)
            login_button = login_page.find_element(LoginPageLocators.SUBMIT_BUTTON)
            login_button.click()
        with allure.step('Находим кнопку разлогина и выходим'):
            logout_button = login_page.find_element(LoginPageLocators.LOGOUT_BUTTON)
            logout_button.click()
        with allure.step('Проверяем ниличие элементов на странице'):
            assert login_page.find_element(LoginPageLocators.LOGIN_INPUT).is_displayed()
            assert login_page.find_element(LoginPageLocators.PASSWORD_INPUT).is_displayed()
        with allure.step('Авторизуемся повторно'):
            login_field = login_page.find_element(LoginPageLocators.LOGIN_INPUT)
            password_field = login_page.find_element(LoginPageLocators.PASSWORD_INPUT)
            login_field.send_keys(LoginPageData.LOGIN_TRUE)
            password_field.send_keys(LoginPageData.PASSWORD_TRUE)
            login_button = login_page.find_element(LoginPageLocators.SUBMIT_BUTTON)
            login_button.click()
            welcome_massage = login_page.find_element(LoginPageLocators.WELCOME_MESSAGE)
        with allure.step('Сверяем фактический результат пременных с теми что есть'):
            assert welcome_massage.text == LoginPageData.WELCOME_USER_TRUE