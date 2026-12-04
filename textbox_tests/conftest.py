import pytest
from selenium import webdriver
from base_page import BasePage
from faker import Faker

@pytest.fixture
def base_url():
    return 'https://qa-guru.github.io/one-page-form/text-box.html'


@pytest.fixture
def start_get(base_url):
    driver = webdriver.Chrome()
    driver.get(base_url)
    yield driver
    driver.quit()


@pytest.fixture
def login_page(start_get, base_url):
    return BasePage(start_get, base_url)

