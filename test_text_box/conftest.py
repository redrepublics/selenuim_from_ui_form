import pytest
from selenium import webdriver
from faker import Faker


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