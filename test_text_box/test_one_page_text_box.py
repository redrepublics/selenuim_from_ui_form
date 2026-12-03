import pytest
import allure
from selenium.webdriver.common.by import By
from faker import Faker
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
# запуск теста с отчетом
# pytest test_text_box/test_one_page_text_box.py::test_box_tc_00_02_03_05 --alluredir=allure-results --clean-alluredir
# allure serve allure-results
# Если хочешь запускать тесты из PyCharm, добавь в Run → Edit Configurations → Additional Arguments:
# --alluredir=allure-results --clean-alluredir
#TODO добавить алюр к логину. Перенести все в классы.
fake = Faker('ru_RU')

@pytest.mark.parametrize(
    'name, email, cur_address, perm_address',
    [
        (fake.name(),fake.email(),fake.address(),fake.address()
        )
    ],
    ids=['Заполнение формы кириллицей']
)
@allure.feature('Тестирование UI text_box ')
@allure.story('Заполнение всех полей. Кириллица. Различные адреса')
@allure.title('Открытие формы')
def test_box_tc_00_02_03_05(test_data,text_box_elements, start_get, name, email, cur_address, perm_address ):
    with allure.step('Находим элемент и заполняем из фикстуры'):
        text_box_elements['name_field'].send_keys(name)
        text_box_elements['email_field'].send_keys(email)
        text_box_elements['curren_field'].send_keys(cur_address)
        text_box_elements['address_field'].send_keys(perm_address)
        text_box_elements['button_field'].click()
    with allure.step('Находим элементы на странице и сохраняем их в переменную'):
        find_name = start_get.find_element(By.XPATH, test_data['NAME']).text
        find_email = start_get.find_element(By.XPATH, test_data['EMAIL']).text
        find_cur_address = start_get.find_element(By.XPATH, test_data['CUR_ADDRESS']).text
        find_perm_address = start_get.find_element(By.XPATH, test_data['PERM_ADDRESS']).text
    with allure.step('Собираем результирующие переменные для сравнения'):
        result_name = f'Name:{name}'
        result_email = f'Email:{email}'
        result_cur_address = f'Current Address :{cur_address}'
        result_perm_address = f'Permananet Address :{perm_address}'
    with allure.step('Проводим нужные проверки того что вводили и того что отобразилось'):
        assert find_name == result_name
        assert find_email == result_email
        assert find_cur_address == result_cur_address
        assert find_perm_address == result_perm_address

@allure.feature('Тестирование UI text_box ')
@allure.story('Открытие нужно страницы с поиском элемента в заголовке')
@allure.title('Простая проверка элементов на странице при открытии')
def test_box_tc_01(start_get, test_data):
    with allure.step('Открытие нужно страницы с поиском элемента в заголовке'):
        text_box_h1 = start_get.find_element(By.XPATH, test_data['TEXT_BOX_H1']).text
        text_box_title = start_get.title
        result_text_box = 'Text Box'
    with allure.step('Сравниваем результат'):
        assert text_box_h1 == result_text_box
        assert text_box_title == result_text_box


@pytest.mark.parametrize(
    'name, email, cur_address, perm_address',
    [
        (fake.name(),fake.email(),fake.address(),fake.address()
        )
    ]
)
@allure.feature('Тестирование UI text_box ')
@allure.story('Заполнение всех полей. Кириллица. Различные адреса')
@allure.title('Ввод специальных символов')
def test_box_tc_04_01(test_data, text_box_elements, start_get, name, email, cur_address, perm_address ):
    with allure.step('Находим куда вводит, и вводим переменные'):
        text_box_elements['name_field'].send_keys(f'@@@@{name}')
        text_box_elements['email_field'].send_keys(email)
        text_box_elements['curren_field'].send_keys(cur_address)
        text_box_elements['address_field'].send_keys(perm_address)
        text_box_elements['button_field'].click()
    #пример с явным ожиданием
    with allure.step('Делаем явное ожидание в течении n-секунд'):
        white_time_driver = WebDriverWait(start_get, 10)
        find_name = white_time_driver.until(
            EC.visibility_of_element_located((By.XPATH, test_data['NAME']))
        ).text

        find_email = white_time_driver.until(
            EC.visibility_of_element_located((By.XPATH, test_data['EMAIL']))
        ).text

        find_cur_address = white_time_driver.until(
            EC.visibility_of_element_located((By.XPATH, test_data['CUR_ADDRESS']))
        ).text

        find_perm_address = white_time_driver.until(
            EC.visibility_of_element_located((By.XPATH, test_data['PERM_ADDRESS']))
        ).text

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

@pytest.mark.parametrize(
    'name, email, cur_address, perm_address',
    [
        (fake.name(),fake.email(),fake.address(),fake.address()
        )
    ]
)
@allure.feature('Тестирование UI text_box ')
@allure.story('Заполнение всех полей. Кириллица. Различные адреса')
@allure.title('Пытаемся сломать e-mail')
def test_box_tc_04_02(text_box_elements, start_get, name, email, cur_address, perm_address ):
    with allure.step('Находим поля и подставляем данные'):
        text_box_elements['name_field'].send_keys(name)
        text_box_elements['email_field'].send_keys(f'@@@@{email}')
        text_box_elements['curren_field'].send_keys(cur_address)
        text_box_elements['address_field'].send_keys(perm_address)
        text_box_elements['button_field'].click()
    with allure.step('Ловим сообщение об ошибке'):
        message = start_get.find_element(By.ID, 'userEmail').get_attribute('validationMessage')
        result_error_massage = f'Введите часть адреса до символа "@". Адрес "@@@@{email}" неполный.'
    with allure.step('Убеждаемся в правильности ошибки'):
        assert message == result_error_massage

@pytest.mark.parametrize(
    'name, email, cur_address, perm_address',
    [
        ('Ольга Петровна Иванова', 'email@email.ru', '@@@@###СПБ', 'СПБ'),
        ('Ольга Петровна Иванова', 'email@email.ru', '@@@@###СПБ', '@@@@###СПБ')
    ]
)
@allure.feature('Тестирование UI text_box ')
@allure.story('Специальные символы')
@allure.title('Пытаемся сломать все остальное')
def test_box_tc_04_02(test_data, text_box_elements, start_get, name, email, cur_address, perm_address):
    with allure.step('Находим и подставляем'):
        text_box_elements['name_field'].send_keys(name)
        text_box_elements['email_field'].send_keys(email)
        text_box_elements['curren_field'].send_keys(cur_address)
        text_box_elements['address_field'].send_keys(perm_address)
        text_box_elements['button_field'].click()
    with allure.step('Определяем нужные элементы'):
        find_name = start_get.find_element(By.XPATH, test_data['NAME']).text
        find_email = start_get.find_element(By.XPATH, test_data['EMAIL']).text
        find_cur_address = start_get.find_element(By.XPATH, test_data['CUR_ADDRESS']).text
        find_perm_address = start_get.find_element(By.XPATH, test_data['PERM_ADDRESS']).text
    with allure.step('Собираем результирующие переменные'):
        result_name = f'Name:{name}'
        result_email = f'Email:{email}'
        result_cur_address = f'Current Address :{cur_address}'
        result_perm_address = f'Permananet Address :{perm_address}'
    with allure.step('Сверяем введенные данные с ожидаемыми'):
        assert find_name == result_name
        assert find_email == result_email
        assert find_cur_address == result_cur_address
        assert find_perm_address == result_perm_address

@allure.feature('Тестирование UI text_box ')
@allure.story('Проверяем формы на пусто')
@allure.title('Пустая форма')
def test_box_tc_6(text_box_elements, test_data, start_get):
    with allure.step('Находим поля, но ничего туда не вводим'):
        text_box_elements['name_field'].send_keys()
        text_box_elements['email_field'].send_keys()
        text_box_elements['curren_field'].send_keys()
        text_box_elements['address_field'].send_keys()
        text_box_elements['button_field'].click()
    with allure.step('Находим ожидаемые элементы'):
        find_name = start_get.find_element(By.XPATH, test_data['NAME']).text
        find_email = start_get.find_element(By.XPATH, test_data['EMAIL']).text
        find_cur_address = start_get.find_element(By.XPATH, test_data['CUR_ADDRESS']).text
        find_perm_address = start_get.find_element(By.XPATH, test_data['PERM_ADDRESS']).text
    with allure.step('Собираем результирующе переменные'):
        result_name = 'Name:'
        result_email = 'Email:'
        result_cur_address = 'Current Address :'
        result_perm_address = 'Permananet Address :'
    with allure.step('Смотрим корректность пустых форм'):
        assert find_name == result_name
        assert find_email == result_email
        assert find_cur_address == result_cur_address
        assert find_perm_address == result_perm_address


@pytest.mark.parametrize(
    'name, email, cur_address, perm_address',
    [
        ('', 'email@email.ru', 'СПБ', 'СПБ'),
        ('Ольга Петровна Иванова', '', 'СПБ', 'СПБ'),
        ('Ольга Петровна Иванова', 'email@email.ru', '', 'СПБ'),
        ('Ольга Петровна Иванова', 'email@email.ru', 'СПб', ''),
    ]
)
@allure.feature('Тестирование UI text_box ')
@allure.story('Заполняем не все поля, четыре итерации')
@allure.title('Последовательно пропускаем все, кроме емейла при заполнении')
def test_box_tc_7(text_box_elements, test_data, start_get,name, email, cur_address, perm_address):
    with allure.step('Находим элемент и заполняем форму в нем'):
        text_box_elements['name_field'].send_keys(name)
        text_box_elements['email_field'].send_keys(email)
        text_box_elements['curren_field'].send_keys(cur_address)
        text_box_elements['address_field'].send_keys(perm_address)
        text_box_elements['button_field'].click()
    with allure.step('Находим элементы после ввода'):
        find_name = start_get.find_element(By.XPATH, test_data['NAME']).text
        find_email = start_get.find_element(By.XPATH, test_data['EMAIL']).text
        find_cur_address = start_get.find_element(By.XPATH, test_data['CUR_ADDRESS']).text
        find_perm_address = start_get.find_element(By.XPATH, test_data['PERM_ADDRESS']).text
    with allure.step('Собираем результирующие переменные'):
        result_name = f'Name:{name}'
        result_email = f'Email:{email}'
        result_cur_address = f'Current Address :{cur_address}'
        result_perm_address = f'Permananet Address :{perm_address}'
    with allure.step('Проверяем корректность отображения'):
        assert find_name == result_name
        assert find_email == result_email
        assert find_cur_address == result_cur_address
        assert find_perm_address == result_perm_address


@pytest.mark.parametrize(
    'name, email, cur_address, perm_address, number',
    [
        (fake.name(), fake.email(), fake.address(), fake.address(), 10)
    ]
)

@allure.feature('Тестирование UI text_box ')
@allure.story('Заполнение perm_addr x10')
@allure.title('Адрес увеличен x10')
def test_box_tc_8(text_box_elements, test_data, start_get, name, email, cur_address, perm_address, number):
    with allure.step('Находим и заполняем'):
        text_box_elements['name_field'].send_keys(name * number)
        text_box_elements['email_field'].send_keys(email)
        text_box_elements['curren_field'].send_keys(cur_address)
        text_box_elements['address_field'].send_keys(perm_address)
        text_box_elements['button_field'].click()
    with allure.step('Снова находим нужное'):
        find_name = start_get.find_element(By.XPATH, test_data['NAME']).text
        find_email = start_get.find_element(By.XPATH, test_data['EMAIL']).text
        find_cur_address = start_get.find_element(By.XPATH, test_data['CUR_ADDRESS']).text
        find_perm_address = start_get.find_element(By.XPATH, test_data['PERM_ADDRESS']).text
    with allure.step('Делаем результирующие переменные'):
        result_name = f'Name:{name * number}'
        result_email = f'Email:{email}'
        result_cur_address = f'Current Address :{cur_address}'
        result_perm_address = f'Permananet Address :{perm_address}'
    with allure.step('Проверяем корректность отображения'):
        assert find_name == result_name
        assert find_email == result_email
        assert find_cur_address == result_cur_address
        assert find_perm_address == result_perm_address