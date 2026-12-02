import pytest
from selenium.webdriver.common.by import By
from faker import Faker
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


fake = Faker('ru_RU')

@pytest.mark.parametrize(
    'name, email, cur_address, perm_address',
    [
        (fake.name(),fake.email(),fake.address(),fake.address()
        )
    ]
)
def test_box_tc_00_02_03_05(test_data,text_box_elements, start_get, name, email, cur_address, perm_address ):
    text_box_elements['name_field'].send_keys(name)
    text_box_elements['email_field'].send_keys(email)
    text_box_elements['curren_field'].send_keys(cur_address)
    text_box_elements['address_field'].send_keys(perm_address)
    text_box_elements['button_field'].click()
    find_name = start_get.find_element(By.XPATH, test_data['NAME']).text
    find_email = start_get.find_element(By.XPATH, test_data['EMAIL']).text
    find_cur_address = start_get.find_element(By.XPATH, test_data['CUR_ADDRESS']).text
    find_perm_address = start_get.find_element(By.XPATH, test_data['PERM_ADDRESS']).text
    result_name = f'Name:{name}'
    result_email = f'Email:{email}'
    result_cur_address = f'Current Address :{cur_address}'
    result_perm_address = f'Permananet Address :{perm_address}'
    assert find_name == result_name
    assert find_email == result_email
    assert find_cur_address == result_cur_address
    assert find_perm_address == result_perm_address

def test_box_tc_01(start_get, test_data):
    text_box_h1 = start_get.find_element(By.XPATH, test_data['TEXT_BOX_H1']).text
    text_box_title = start_get.title
    result_text_box = 'Text Box'
    assert text_box_h1 == result_text_box
    assert text_box_title == result_text_box


@pytest.mark.parametrize(
    'name, email, cur_address, perm_address',
    [
        (fake.name(),fake.email(),fake.address(),fake.address()
        )
    ]
)
def test_box_tc_04_01(test_data, text_box_elements, start_get, name, email, cur_address, perm_address ):
    text_box_elements['name_field'].send_keys(f'@@@@{name}')
    text_box_elements['email_field'].send_keys(email)
    text_box_elements['curren_field'].send_keys(cur_address)
    text_box_elements['address_field'].send_keys(perm_address)
    text_box_elements['button_field'].click()
    #пример с явным ожиданием
    #todo вынести в метод-фикстуру для ожидания по странице
    white_time_driver = WebDriverWait(start_get, 10)
    find_name = white_time_driver.until(
        EC.visibility_of_element_located((By.XPATH, test_data['NAME']))
    ).text

    find_email = white_time_driver.until(
        EC.visibility_of_element_located((By.XPATH, test_data['EMAIL']))
    ).text

    find_cur_address = start_get.find_element(By.XPATH, test_data['CUR_ADDRESS']).text
    find_perm_address = start_get.find_element(By.XPATH, test_data['PERM_ADDRESS']).text
    result_name = f'Name:@@@@{name}'
    result_email = f'Email:{email}'
    result_cur_address = f'Current Address :{cur_address}'
    result_perm_address = f'Permananet Address :{perm_address}'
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
def test_box_tc_04_02(text_box_elements, start_get, name, email, cur_address, perm_address ):
    text_box_elements['name_field'].send_keys(name)
    text_box_elements['email_field'].send_keys(f'@@@@{email}')
    text_box_elements['curren_field'].send_keys(cur_address)
    text_box_elements['address_field'].send_keys(perm_address)
    text_box_elements['button_field'].click()
    message = start_get.find_element(By.ID, 'userEmail').get_attribute('validationMessage')
    result_error_massage = f'Введите часть адреса до символа "@". Адрес "@@@@{email}" неполный.'
    assert message == result_error_massage

@pytest.mark.parametrize(
    'name, email, cur_address, perm_address',
    [
        ('Ольга Петровна Иванова', 'email@email.ru', '@@@@###СПБ', 'СПБ'),
        ('Ольга Петровна Иванова', 'email@email.ru', '@@@@###СПБ', '@@@@###СПБ')
    ]
)
def test_box_tc_04_02(test_data, text_box_elements, start_get, name, email, cur_address, perm_address):
    text_box_elements['name_field'].send_keys(name)
    text_box_elements['email_field'].send_keys(email)
    text_box_elements['curren_field'].send_keys(cur_address)
    text_box_elements['address_field'].send_keys(perm_address)
    text_box_elements['button_field'].click()
    find_name = start_get.find_element(By.XPATH, test_data['NAME']).text
    find_email = start_get.find_element(By.XPATH, test_data['EMAIL']).text
    find_cur_address = start_get.find_element(By.XPATH, test_data['CUR_ADDRESS']).text
    find_perm_address = start_get.find_element(By.XPATH, test_data['PERM_ADDRESS']).text
    result_name = f'Name:{name}'
    result_email = f'Email:{email}'
    result_cur_address = f'Current Address :{cur_address}'
    result_perm_address = f'Permananet Address :{perm_address}'
    assert find_name == result_name
    assert find_email == result_email
    assert find_cur_address == result_cur_address
    assert find_perm_address == result_perm_address

def test_box_tc_6(text_box_elements, test_data, start_get):
    text_box_elements['name_field'].send_keys()
    text_box_elements['email_field'].send_keys()
    text_box_elements['curren_field'].send_keys()
    text_box_elements['address_field'].send_keys()
    text_box_elements['button_field'].click()
    find_name = start_get.find_element(By.XPATH, test_data['NAME']).text
    find_email = start_get.find_element(By.XPATH, test_data['EMAIL']).text
    find_cur_address = start_get.find_element(By.XPATH, test_data['CUR_ADDRESS']).text
    find_perm_address = start_get.find_element(By.XPATH, test_data['PERM_ADDRESS']).text
    result_name = 'Name:'
    result_email = 'Email:'
    result_cur_address = 'Current Address :'
    result_perm_address = 'Permananet Address :'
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
def test_box_tc_7(text_box_elements, test_data, start_get,name, email, cur_address, perm_address):
    text_box_elements['name_field'].send_keys(name)
    text_box_elements['email_field'].send_keys(email)
    text_box_elements['curren_field'].send_keys(cur_address)
    text_box_elements['address_field'].send_keys(perm_address)
    text_box_elements['button_field'].click()
    find_name = start_get.find_element(By.XPATH, test_data['NAME']).text
    find_email = start_get.find_element(By.XPATH, test_data['EMAIL']).text
    find_cur_address = start_get.find_element(By.XPATH, test_data['CUR_ADDRESS']).text
    find_perm_address = start_get.find_element(By.XPATH, test_data['PERM_ADDRESS']).text
    result_name = f'Name:{name}'
    result_email = f'Email:{email}'
    result_cur_address = f'Current Address :{cur_address}'
    result_perm_address = f'Permananet Address :{perm_address}'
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
def test_box_tc_8(text_box_elements, test_data, start_get, name, email, cur_address, perm_address, number):
    text_box_elements['name_field'].send_keys(name * number)
    text_box_elements['email_field'].send_keys(email)
    text_box_elements['curren_field'].send_keys(cur_address)
    text_box_elements['address_field'].send_keys(perm_address)
    text_box_elements['button_field'].click()
    find_name = start_get.find_element(By.XPATH, test_data['NAME']).text
    find_email = start_get.find_element(By.XPATH, test_data['EMAIL']).text
    find_cur_address = start_get.find_element(By.XPATH, test_data['CUR_ADDRESS']).text
    find_perm_address = start_get.find_element(By.XPATH, test_data['PERM_ADDRESS']).text
    result_name = f'Name:{name * number}'
    result_email = f'Email:{email}'
    result_cur_address = f'Current Address :{cur_address}'
    result_perm_address = f'Permananet Address :{perm_address}'
    assert find_name == result_name
    assert find_email == result_email
    assert find_cur_address == result_cur_address
    assert find_perm_address == result_perm_address