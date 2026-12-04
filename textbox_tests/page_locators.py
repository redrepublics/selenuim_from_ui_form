from selenium.webdriver.common.by import By


class TextBoxPageLocators:

    # Локаторы элементов формы
    NAME_INPUT = (By.ID, 'userName')
    EMAIL_INPUT = (By.ID, 'userEmail')
    CURRENT_ADDRESS_INPUT = (By.ID, 'currentAddress')
    PERMANENT_ADDRESS_INPUT = (By.ID, 'permanentAddress')
    SUBMIT_BUTTON = (By.ID, 'submit')

    # Локаторы текстовых элементов
    NAME_OUTPUT = (By.ID, 'name')
    EMAIL_OUTPUT = (By.ID, 'email')
    CURRENT_ADDRESS_OUTPUT = (By.XPATH, '/html/body/main/section/div/p[3]')
    PERMANENT_ADDRESS_OUTPUT = (By.XPATH, '/html/body/main/section/div/p[4]')
    TEXT_BOX_H1 = (By.XPATH, '/html/body/main/section/h1')