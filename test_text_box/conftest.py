import pytest
from selenium import webdriver
from faker import Faker


# LOGIN_TRUE = 'user1'
# PASSWORD_TRUE = 'password1'
# LOGIN_INPUT = 'login-input'
# PASSWORD_INPUT = 'password-input'
# SUBMIT_BUTTON = 'submit-button'
# LOGOUT_BUTTON = 'logout-button'
# ERROR_MESSAGE = 'error-message'
# WELCOME_MESSAGE = 'welcome-message'
# WELCOME_USER_TRUE = 'Welcome, user1!'
# LOGIN_TEXT_UI = 'Login'
# PASSWORD_TEXT_UI = 'Password'
# XPATCH_LOGIN_UI = '//*[@id="login-form"]/div[1]/label'
# XPATCH_PASSWORD_UI = '//*[@id="login-form"]/div[2]/label'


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