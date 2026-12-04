# запуск теста с отчетом
# pytest test_text_box/test_one_page_text_box.py::test_box_tc_00_02_03_05 --alluredir=allure-results --clean-alluredir
# allure serve allure-results
# Если хочешь запускать тесты из PyCharm, добавь в Run → Edit Configurations → Additional Arguments:
# --alluredir=allure-results --clean-alluredir

import pytest
import allure

from faker import Faker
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