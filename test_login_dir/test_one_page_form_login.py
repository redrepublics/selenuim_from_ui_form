from selenium.webdriver.common.by import By

from conftest import *


def test_tc_01(start_get,test_data):
    login_field = start_get.find_element(By.XPATH, test_data['XPATCH_LOGIN_UI'])
    password_field = start_get.find_element(By.XPATH, test_data['XPATCH_PASSWORD_UI'])
    assert login_field.text == test_data['LOGIN_TEXT_UI']
    assert password_field.text == test_data['PASSWORD_TEXT_UI']


def test_tc_02(start_get, test_data):
    login_field = start_get.find_element(By.ID, test_data['LOGIN_INPUT'])
    password_field = start_get.find_element(By.ID, test_data['PASSWORD_INPUT'])
    login_field.send_keys(test_data['LOGIN_TRUE'])
    password_field.send_keys(test_data['PASSWORD_TRUE'])
    login_button = start_get.find_element(By.ID, test_data['SUBMIT_BUTTON'])
    login_button.click()
    welcome_message = start_get.find_element(By.ID, test_data['WELCOME_MESSAGE']).text
    assert welcome_message == test_data['WELCOME_USER_TRUE']


@pytest.mark.parametrize(
    'login, password, err_message',
    [
        ('user1_fail', 'password1', 'Wrong login or password'),
        ('user1', 'password1_fail', 'Wrong login or password'),
        ('user1_fail', 'password1_fail', 'Wrong login or password')
    ]
)
def test_tc_03_04_05(start_get, test_data, login, password, err_message):
    login_field = start_get.find_element(By.ID, test_data['LOGIN_INPUT'])
    password_field = start_get.find_element(By.ID, test_data['PASSWORD_INPUT'])
    login_field.send_keys(login)
    password_field.send_keys(password)
    login_button = start_get.find_element(By.ID, test_data['SUBMIT_BUTTON'])
    login_button.click()
    error_message = start_get.find_element(By.ID, test_data['ERROR_MESSAGE']).text
    assert error_message == err_message


@pytest.mark.parametrize(
    'login, password, err_message',
    [
        ('', '', 'Login and password are required (minimum 3 and 6 characters)'),
        ('', 'password1', 'Login is required (minimum 3 characters)'),
        ('user1', '', 'Password is required (minimum 6 characters)'),
    ]
)
def test_tc_06_07_08(start_get, test_data, login, password, err_message):
    login_field = start_get.find_element(By.ID, test_data['LOGIN_INPUT'])
    password_field = start_get.find_element(By.ID, test_data['PASSWORD_INPUT'])
    login_field.send_keys(login)
    password_field.send_keys(password)
    login_button = start_get.find_element(By.ID, test_data['SUBMIT_BUTTON'])
    login_button.click()
    error_message = start_get.find_element(By.ID, test_data['ERROR_MESSAGE']).text
    assert error_message == err_message



@pytest.mark.parametrize(
    'login, password, err_message',
    [
        ('user 1', 'password1', 'Wrong login or password'),
        ('user1', 'pas swo rd1', 'Wrong login or password'),
        ('user1', '', 'Password is required (minimum 6 characters)'),
    ]
)
def test_tc_09_10_11(start_get, test_data, login, password, err_message):
    login_field = start_get.find_element(By.ID, test_data['LOGIN_INPUT'])
    password_field = start_get.find_element(By.ID, test_data['PASSWORD_INPUT'])
    login_field.send_keys(login)
    password_field.send_keys(password)
    login_button = start_get.find_element(By.ID, test_data['SUBMIT_BUTTON'])
    login_button.click()
    error_message = start_get.find_element(By.ID, test_data['ERROR_MESSAGE']).text
    assert error_message == err_message


def test_tc_12(start_get, test_data):
    login_field = start_get.find_element(By.ID, test_data['LOGIN_INPUT'])
    password_field = start_get.find_element(By.ID, test_data['PASSWORD_INPUT'])
    login_field.send_keys(test_data['LOGIN_TRUE'])
    password_field.send_keys(test_data['PASSWORD_TRUE'])
    login_button = start_get.find_element(By.ID, test_data['SUBMIT_BUTTON'])
    login_button.click()
    logout_button = start_get.find_element(By.ID, test_data['LOGOUT_BUTTON'])
    assert logout_button.is_displayed()
    logout_button.click()
    login_field = start_get.find_element(By.XPATH, test_data['XPATCH_LOGIN_UI'])
    password_field = start_get.find_element(By.XPATH, test_data['XPATCH_PASSWORD_UI'])
    assert login_field.text == test_data['LOGIN_TEXT_UI']
    assert password_field.text == test_data['PASSWORD_TEXT_UI']


def test_tc_13(start_get, test_data):
    login_field = start_get.find_element(By.ID, test_data['LOGIN_INPUT'])
    password_field = start_get.find_element(By.ID, test_data['PASSWORD_INPUT'])
    login_field.send_keys(test_data['LOGIN_TRUE'])
    password_field.send_keys(test_data['PASSWORD_TRUE'])
    login_button = start_get.find_element(By.ID, test_data['SUBMIT_BUTTON'])
    login_button.click()
    logout_button = start_get.find_element(By.ID, test_data['LOGOUT_BUTTON'])
    assert logout_button.is_displayed()
    logout_button.click()
    login_field = start_get.find_element(By.XPATH, test_data['XPATCH_LOGIN_UI'])
    password_field = start_get.find_element(By.XPATH, test_data['XPATCH_PASSWORD_UI'])
    assert login_field.text == test_data['LOGIN_TEXT_UI']
    assert password_field.text == test_data['PASSWORD_TEXT_UI']
    login_field = start_get.find_element(By.ID, test_data['LOGIN_INPUT'])
    password_field = start_get.find_element(By.ID, test_data['PASSWORD_INPUT'])
    login_field.send_keys(test_data['LOGIN_TRUE'])
    password_field.send_keys(test_data['PASSWORD_TRUE'])
    login_button = start_get.find_element(By.ID, test_data['SUBMIT_BUTTON'])
    login_button.click()
    welcome_message = start_get.find_element(By.ID, test_data['WELCOME_MESSAGE']).text
    assert welcome_message == test_data['WELCOME_USER_TRUE']