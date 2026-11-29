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
def test_box_tc01(start_get, name, email, cur_address, perm_address ):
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


    time.sleep(5)



