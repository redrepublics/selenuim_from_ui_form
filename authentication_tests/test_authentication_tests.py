from base_page import BasePage
from login_page_locators import LoginPageLocators
from  login_page_data import LoginPageData
import allure

class TestLogin:
    @allure.feature('Тестирование UI Login page')
    @allure.story('Заходим на сттраницу')
    @allure.title('Открытие формы')
    def test_open_page_login(self, start_get,base_url, login_page):
        with allure.step('Находим нужные элементы'):
            login_field = login_page.find_element(LoginPageLocators.LOGIN_TEXT_UI)
            password_field = login_page.find_element(LoginPageLocators.PASSWORD_TEXT_UI)
        with allure.step('Сверяем фактический результат пременных с теми что есть'):
            assert login_field.text == LoginPageData.LOGIN_TEXT_UI
            assert password_field.text == LoginPageData.PASSWORD_TEXT_UI

    @allure.feature('Тестирование UI Login page')
    @allure.story('Авторизация')
    @allure.title('Приветственное парсонализированное сообщение')
    def test_login_page(self, start_get,base_url, login_page):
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




# def test_tc_02(start_get, test_data):
#     login_field = start_get.find_element(By.ID, test_data['LOGIN_INPUT'])
#     password_field = start_get.find_element(By.ID, test_data['PASSWORD_INPUT'])
#     login_field.send_keys(test_data['LOGIN_TRUE'])
#     password_field.send_keys(test_data['PASSWORD_TRUE'])
#     login_button = start_get.find_element(By.ID, test_data['SUBMIT_BUTTON'])
#     login_button.click()
#     welcome_message = start_get.find_element(By.ID, test_data['WELCOME_MESSAGE']).text
#     assert welcome_message == test_data['WELCOME_USER_TRUE']


