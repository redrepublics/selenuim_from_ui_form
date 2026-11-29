import time
from selenium.webdriver.common.by import By

from conftest import *


def test_box_tc01(start_get):
    name_field = start_get.find_element(By.ID, 'userName')
    email_field = start_get.find_element(By.ID, 'userEmail')
    curren_field = start_get.find_element(By.ID, 'currentAddress')
    address_field = start_get.find_element(By.ID, 'permanentAddress')
    button_filed = start_get.find_element(By.ID, 'submit')
    name_field.send_keys('UserNameVlad')
    time.sleep(10)



