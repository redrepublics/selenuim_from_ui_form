import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

from conftest import *


def test_tc_01(start_get):
    login_field = start_get.find_element(By.XPATH, '//*[@id="login-form"]/div[1]/label')
    password_field = start_get.find_element(By.XPATH, '//*[@id="login-form"]/div[2]/label')
    assert login_field.text == 'Login'
    assert password_field.text == 'Password'


def test_tc_02(start_get):
    login_field = start_get.find_element(By.ID, LOGIN_INPUT)
    password_field = start_get.find_element(By.ID, PASSWORD_INPUT)
    login_field.send_keys(LOGIN_TRUE)
    password_field.send_keys(PASSWORD_TRUE)
    login_button = start_get.find_element(By.ID, SUBMIT_BUTTON)
    login_button.click()
    welcome_message = start_get.find_element(By.ID, 'welcome-message').text
    assert welcome_message == 'Welcome, user1!'


@pytest.mark.parametrize(
    'login, password, err_message',
    [
        ('user1_fail', 'password1', 'Wrong login or password'),
        ('user1', 'password1_fail', 'Wrong login or password'),
        ('user1_fail', 'password1_fail', 'Wrong login or password')
    ]
)
def test_tc_03_04_05(start_get, login, password, err_message):
    login_field = start_get.find_element(By.ID, LOGIN_INPUT)
    password_field = start_get.find_element(By.ID, PASSWORD_INPUT)
    login_field.send_keys(login)
    password_field.send_keys(password)
    login_button = start_get.find_element(By.ID, SUBMIT_BUTTON)
    login_button.click()
    error_message = start_get.find_element(By.ID, ERROR_MESSAGE).text
    assert error_message == err_message


@pytest.mark.parametrize(
    'login, password, err_message',
    [
        ('', '', 'Login and password are required (minimum 3 and 6 characters)'),
        ('', 'password1', 'Login is required (minimum 3 characters)'),
        ('user1', '', 'Password is required (minimum 6 characters)'),
    ]
)
def test_tc_06_07_08(start_get, login, password, err_message):
    login_field = start_get.find_element(By.ID, LOGIN_INPUT)
    password_field = start_get.find_element(By.ID, PASSWORD_INPUT)
    login_field.send_keys(login)
    password_field.send_keys(password)
    login_button = start_get.find_element(By.ID, SUBMIT_BUTTON)
    login_button.click()
    error_message = start_get.find_element(By.ID, ERROR_MESSAGE).text
    assert error_message == err_message



@pytest.mark.parametrize(
    'login, password, err_message',
    [
        ('user 1', 'password1', 'Wrong login or password'),
        ('user1', 'pas swo rd1', 'Wrong login or password'),
        ('user1', '', 'Password is required (minimum 6 characters)'),
    ]
)
def test_tc_09_10(start_get, login, password, err_message):
    login_field = start_get.find_element(By.ID, LOGIN_INPUT)
    password_field = start_get.find_element(By.ID, PASSWORD_INPUT)
    login_field.send_keys(login)
    password_field.send_keys(password)
    login_button = start_get.find_element(By.ID, SUBMIT_BUTTON)
    login_button.click()
    error_message = start_get.find_element(By.ID, ERROR_MESSAGE).text
    assert error_message == err_message


def test_tc_11(start_get):
    login_field = start_get.find_element(By.ID, LOGIN_INPUT)
    password_field = start_get.find_element(By.ID, PASSWORD_INPUT)
    login_field.send_keys(LOGIN_TRUE)
    password_field.send_keys(PASSWORD_TRUE)
    login_button = start_get.find_element(By.ID, SUBMIT_BUTTON)
    login_button.click()
    logout_button = start_get.find_element(By.ID, LOGOUT_BUTTON)
    assert logout_button.is_displayed()
    logout_button.click()
    login_field = start_get.find_element(By.XPATH, '//*[@id="login-form"]/div[1]/label')
    password_field = start_get.find_element(By.XPATH, '//*[@id="login-form"]/div[2]/label')
    assert login_field.text == 'Login'
    assert password_field.text == 'Password'


def test_tc_12(start_get):
    login_field = start_get.find_element(By.ID, LOGIN_INPUT)
    password_field = start_get.find_element(By.ID, PASSWORD_INPUT)
    login_field.send_keys(LOGIN_TRUE)
    password_field.send_keys(PASSWORD_TRUE)
    login_button = start_get.find_element(By.ID, SUBMIT_BUTTON)
    login_button.click()
    logout_button = start_get.find_element(By.ID, LOGOUT_BUTTON)
    assert logout_button.is_displayed()
    logout_button.click()
    login_field = start_get.find_element(By.XPATH, '//*[@id="login-form"]/div[1]/label')
    password_field = start_get.find_element(By.XPATH, '//*[@id="login-form"]/div[2]/label')
    assert login_field.text == 'Login'
    assert password_field.text == 'Password'
    login_field = start_get.find_element(By.ID, LOGIN_INPUT)
    password_field = start_get.find_element(By.ID, PASSWORD_INPUT)
    login_field.send_keys(LOGIN_TRUE)
    password_field.send_keys(PASSWORD_TRUE)
    login_button = start_get.find_element(By.ID, SUBMIT_BUTTON)
    login_button.click()
    welcome_message = start_get.find_element(By.ID, 'welcome-message').text
    assert welcome_message == 'Welcome, user1!'
