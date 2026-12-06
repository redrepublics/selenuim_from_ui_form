# запуск теста с отчетом
# pytest old_test_text_box/test_one_page_text_box.py::test_box_tc_00_02_03_05 --alluredir=allure-results --clean-alluredir
# allure serve allure-results
# Если хочешь запускать тесты из PyCharm, добавь в Run → Edit Configurations → Additional Arguments:
# --alluredir=allure-results --clean-alluredir
import pytest
import allure

from faker import Faker
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from page_locators import TextBoxPageLocators

fake = Faker('ru_RU')


class TestTextBox:
    @pytest.mark.parametrize(
        'name, email, cur_address, perm_address',
        [
            (fake.name(), fake.email(), fake.address(), fake.address()
             )
        ]
    )
    @allure.feature('Тестирование UI text_box ')
    @allure.story('Заполнение всех полей. Кириллица. Различные адреса')
    @allure.title('Открытие формы')
    def test_text_box_form_with_cyrillic_data(self,login_page,start_get,base_url,name,email,cur_address,perm_address):
        with allure.step('Находим нужные элементы и вводим переменные из фикстуры'):
            name_filed = login_page.find_element(TextBoxPageLocators.NAME_INPUT)
            name_filed.send_keys(name)
            email_field = login_page.find_element(TextBoxPageLocators.EMAIL_INPUT)
            email_field.send_keys(email)
            cur_address_field = login_page.find_element(TextBoxPageLocators.CURRENT_ADDRESS_INPUT)
            cur_address_field.send_keys(cur_address)
            address_field = login_page.find_element(TextBoxPageLocators.PERMANENT_ADDRESS_INPUT)
            address_field.send_keys(perm_address)
            button_filed = login_page.find_element(TextBoxPageLocators.SUBMIT_BUTTON)
            button_filed.click()
        with allure.step('Собираем результирующие переменные для сравнения'):
            result_name = f'Name:{name}'
            result_email = f'Email:{email}'
            result_cur_address = f'Current Address :{cur_address}'
            result_perm_address = f'Permananet Address :{perm_address}'
        with allure.step('Находим результаты заполнения формы'):
            find_name = login_page.find_element(TextBoxPageLocators.NAME_OUTPUT).text
            find_email = login_page.find_element(TextBoxPageLocators.EMAIL_OUTPUT).text
            find_cur_address = login_page.find_element(TextBoxPageLocators.CURRENT_ADDRESS_OUTPUT).text
            find_perm_address = login_page.find_element(TextBoxPageLocators.PERMANENT_ADDRESS_OUTPUT).text
        with allure.step('Проводим проверки'):
            assert find_name == result_name
            assert find_email == result_email
            assert find_cur_address == result_cur_address
            assert find_perm_address == result_perm_address

    @allure.feature('Тестирование UI text_box ')
    @allure.story('Открытие нужно страницы с поиском элемента в заголовке')
    @allure.title('Простая проверка элементов на странице при открытии')
    def test_text_box_page_is_opened(self, login_page,start_get,base_url):
        with allure.step('Открытие нужно страницы с поиском элемента в заголовке'):
            text_box_h1 = login_page.find_element(TextBoxPageLocators.TEXT_BOX_H1).text
            text_box_title = start_get.title
            result_text_box = 'Text Box'
        with allure.step('Сравниваем результат title и h1'):
            assert text_box_h1 == result_text_box
            assert text_box_title == result_text_box

    @pytest.mark.parametrize(
        'name, email, cur_address, perm_address',
        [
            (fake.name(), fake.email(), fake.address(), fake.address()
             )
        ]
    )
    @allure.feature('Тестирование UI text_box ')
    @allure.story('Заполнение всех полей. Кириллица. Различные адреса')
    @allure.title('Ввод специальных символов')
    def test_text_box_form_with_special_characters(self, login_page,start_get,base_url,name,email,cur_address,perm_address):
        withe_time_driver = WebDriverWait(start_get, 10)
        with allure.step('Находим куда вводит, и вводим переменные'):
            name_filed = login_page.find_element(TextBoxPageLocators.NAME_INPUT)
            name_filed.send_keys(f'@@@@{name}')
            email_field = login_page.find_element(TextBoxPageLocators.EMAIL_INPUT)
            email_field.send_keys(email)
            cur_address_field = login_page.find_element(TextBoxPageLocators.CURRENT_ADDRESS_INPUT)
            cur_address_field.send_keys(cur_address)
            address_field = login_page.find_element(TextBoxPageLocators.PERMANENT_ADDRESS_INPUT)
            address_field.send_keys(perm_address)
            button_filed = login_page.find_element(TextBoxPageLocators.SUBMIT_BUTTON)
            button_filed.click()
        with allure.step('Ожидаем появление нужных элементов на странице'):
            find_name = withe_time_driver.until(EC.presence_of_element_located(TextBoxPageLocators.NAME_OUTPUT)).text
            find_email = withe_time_driver.until(EC.presence_of_element_located(TextBoxPageLocators.EMAIL_OUTPUT)).text
            find_cur_address = withe_time_driver.until(EC.presence_of_element_located(TextBoxPageLocators.CURRENT_ADDRESS_OUTPUT)).text
            find_perm_address = withe_time_driver.until(EC.presence_of_element_located(TextBoxPageLocators.PERMANENT_ADDRESS_OUTPUT)).text
        with allure.step('Собираем результирующие переменные'):
            result_name = f'Name:@@@@{name}'
            result_email = f'Email:{email}'
            result_cur_address = f'Current Address :{cur_address}'
            result_perm_address = f'Permananet Address :{perm_address}'
        with allure.step('Проверяем заполнение'):
            assert find_name == result_name
            assert find_email == result_email
            assert find_cur_address == result_cur_address
            assert find_perm_address == result_perm_address