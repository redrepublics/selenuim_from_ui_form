from selenium.webdriver.common.by import By


class LoginPageLocators:

    # Локаторы элементов
    LOGIN_INPUT = (By.ID, 'login-input')
    PASSWORD_INPUT = (By.ID, 'password-input')
    SUBMIT_BUTTON = (By.ID, 'submit-button')
    LOGOUT_BUTTON = (By.ID, 'logout-button')
    ERROR_MESSAGE = (By.ID, 'error-message')
    WELCOME_MESSAGE = (By.ID, 'welcome-message')

    # Локаторы текстовых элементов
    LOGIN_TEXT_UI = (By.XPATH, '//*[@id="login-form"]/div[1]/label')
    PASSWORD_TEXT_UI = (By.XPATH, '//*[@id="login-form"]/div[2]/label')
