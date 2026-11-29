import pytest
from selenium import webdriver


LOGIN_TRUE = 'user1'
PASSWORD_TRUE = 'password1'
LOGIN_INPUT = 'login-input'
PASSWORD_INPUT = 'password-input'
SUBMIT_BUTTON = 'submit-button'
LOGOUT_BUTTON = 'logout-button'
ERROR_MESSAGE = 'error-message'


@pytest.fixture
def start_get():
    base_url_login = 'https://qa-guru.github.io/one-page-form/login.html'
    driver = webdriver.Chrome()
    driver.get(base_url_login)

    yield driver

    driver.quit()