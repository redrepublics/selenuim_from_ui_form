import time
import pytest
from selenium.webdriver.common.by import By
from faker import Faker

fake = Faker('ru_RU')

@pytest.mark.parametrize(
    'name, email, cur_address, perm_address',
    [
        (fake.name(),fake.email(),fake.address(),fake.address()
        )
    ]
)
def test_box_tc_00_01_02(start_get, name, email, cur_address, perm_address ):
    name_field = start_get.find_element(By.ID, 'userName')
    email_field = start_get.find_element(By.ID, 'userEmail')
    curren_field = start_get.find_element(By.ID, 'currentAddress')
    address_field = start_get.find_element(By.ID, 'permanentAddress')
    button_filed = start_get.find_element(By.ID, 'submit')
    name_field.send_keys(name)
    email_field.send_keys(email)
    curren_field.send_keys(cur_address)
    address_field.send_keys(perm_address)
    button_filed.click()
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
