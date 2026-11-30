import time
import pytest
from selenium.webdriver.common.by import By
from faker import Faker

from test_text_box.conftest import start_get

fake = Faker('ru_RU')

@pytest.mark.parametrize(
    'name, email, cur_address, perm_address',
    [
        (fake.name(),fake.email(),fake.address(),fake.address()
        )
    ]
)
def test_box_tc_00(text_box_elements, start_get, name, email, cur_address, perm_address ):
    text_box_elements['name_field'].send_keys(name)
    text_box_elements['email_field'].send_keys(email)
    text_box_elements['curren_field'].send_keys(cur_address)
    text_box_elements['address_field'].send_keys(perm_address)
    text_box_elements['button_field'].click()
    find_name = start_get.find_element(By.XPATH, '//*[@id="name"]').text
    find_email = start_get.find_element(By.XPATH, '//*[@id="email"]').text
    find_cur_address = start_get.find_element(By.XPATH, '/html/body/main/section/div/p[3]').text
    find_perm_address = start_get.find_element(By.XPATH, '/html/body/main/section/div/p[4]').text
    result_name = f'Name:{name}'
    result_email = f'Email:{email}'
    result_cur_address = f'Current Address :{cur_address}'
    result_perm_address = f'Permananet Address :{perm_address}'
    assert find_name == result_name
    assert find_email == result_email
    assert find_cur_address == result_cur_address
    assert find_perm_address == result_perm_address

def test_box_tc_01(start_get):
    text_box_h1 = start_get.find_element(By.XPATH, '/html/body/main/section/h1').text
    text_box_title = start_get.title
    result_text_box = 'Text Box'
    assert text_box_h1 == result_text_box
    assert text_box_title == result_text_box