import pytest
from selenium import webdriver
from faker import Faker
from selenium.webdriver.common.by import By

@pytest.fixture
def start_get():
    base_url_login = 'https://qa-guru.github.io/one-page-form/text-box.html'
    driver = webdriver.Chrome()
    driver.get(base_url_login)

    yield driver

    driver.quit()

@pytest.fixture
def fake_data():
    fake = Faker('ru_RU')
    return (
        fake.name(),
        fake.email(),
        fake.address(),
        fake.address()
    )

@pytest.fixture
def text_box_elements(start_get):
    return {
        'name_field': start_get.find_element(By.ID, 'userName'),
        'email_field': start_get.find_element(By.ID, 'userEmail'),
        'curren_field': start_get.find_element(By.ID, 'currentAddress'),
        'address_field': start_get.find_element(By.ID, 'permanentAddress'),
        'button_field': start_get.find_element(By.ID, 'submit')
    }