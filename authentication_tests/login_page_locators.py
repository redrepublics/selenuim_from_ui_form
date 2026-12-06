from selenium.webdriver.common.by import By


class LoginPageLocators:
    # Класс содержит локаторы элементов страницы авторизации.
    # Локатор помогает Selenium найти нужный элемент на странице.

    # Локатор поля для ввода логина
    LOGIN_INPUT = (By.ID, 'login-input')

    # Локатор поля для ввода пароля
    PASSWORD_INPUT = (By.ID, 'password-input')

    # Локатор кнопки для отправки формы авторизации
    SUBMIT_BUTTON = (By.ID, 'submit-button')

    # Локатор кнопки выхода из аккаунта
    LOGOUT_BUTTON = (By.ID, 'logout-button')

    # Локатор сообщения об ошибке при неудачной авторизации
    ERROR_MESSAGE = (By.ID, 'error-message')

    # Локатор приветственного сообщения после успешной авторизации
    WELCOME_MESSAGE = (By.ID, 'welcome-message')

    # Локаторы текстовых подписей полей формы.
    # Здесь используется XPath, чтобы найти label внутри формы.

    # Локатор подписи поля логина
    LOGIN_TEXT_UI = (By.XPATH, '//*[@id="login-form"]/div[1]/label')

    # Локатор подписи поля пароля
    PASSWORD_TEXT_UI = (By.XPATH, '//*[@id="login-form"]/div[2]/label')
