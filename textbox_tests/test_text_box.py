# запуск теста с отчетом
# pytest old_test_text_box/test_one_page_text_box.py::test_box_tc_00_02_03_05 --alluredir=allure-results --clean-alluredir
# allure serve allure-results
# Если хочешь запускать тесты из PyCharm, добавь в Run → Edit Configurations → Additional Arguments:
# --alluredir=allure-results --clean-alluredir
import pytest
import allure

from faker import Faker
from page_locators import TextBoxPageLocators

fake = Faker('ru_RU')


class TestTextBox:
    # Параметризация теста — передаём в тест четыре переменные:
    # name, email, cur_address, perm_address
    @pytest.mark.parametrize(
        'name, email, cur_address, perm_address',
        [
            # Faker генерирует тестовые данные:
            # fake.name() — случайное имя и фамилию
            # fake.email() — случайный email
            # fake.address() — случайный адрес
            # fake.address() — ещё один случайный адрес
            (fake.name(), fake.email(), fake.address(), fake.address())
        ]
    )
    # Allure: указываем функциональную область тестирования
    @allure.feature('Тестирование UI text_box ')
    # Allure: указываем сценарий, к которому относится тест
    @allure.story('Заполнение всех полей. Кириллица. Различные адреса')
    # Allure: задаём название теста в отчёте
    @allure.title('Заполнение формы кириллицей')
    # Основной метод теста
    def test_text_box_form_with_cyrillic_data(
            self, login_page, name, email, cur_address, perm_address
    ):
        # Шаг 1. Находим поля формы и вводим в них тестовые данные
        with allure.step('Находим нужные элементы и вводим переменные'):
            # Находим поле имени по локатору NAME_INPUT
            name_field = login_page.find_element(TextBoxPageLocators.NAME_INPUT)

            # Вводим в поле имя, полученное от Faker
            name_field.send_keys(name)

            # Находим поле email
            email_field = login_page.find_element(TextBoxPageLocators.EMAIL_INPUT)

            # Вводим сгенерированный email
            email_field.send_keys(email)

            # Находим поле текущего адреса
            cur_address_field = login_page.find_element(
                TextBoxPageLocators.CURRENT_ADDRESS_INPUT
            )

            # Вводим первый сгенерированный адрес
            cur_address_field.send_keys(cur_address)

            # Находим поле постоянного адреса
            address_field = login_page.find_element(
                TextBoxPageLocators.PERMANENT_ADDRESS_INPUT
            )

            # Вводим второй сгенерированный адрес
            address_field.send_keys(perm_address)

            # Находим кнопку Submit
            button_field = login_page.find_element(TextBoxPageLocators.SUBMIT_BUTTON)

            # Нажимаем кнопку для отправки формы
            button_field.click()

        # Шаг 2. Формируем ожидаемые результаты,
        # То есть то, что мы хотим увидеть после отправки формы
        with allure.step('Собираем результирующие переменные для сравнения'):
            result_name = f'Name:{name}'
            result_email = f'Email:{email}'
            result_cur_address = f'Current Address :{cur_address}'
            result_perm_address = f'Permananet Address :{perm_address}'

        # Шаг 3. Получаем фактические результаты со страницы
        with allure.step('Находим результаты заполнения формы'):
            # Находим элемент с отображённым именем и забираем его текст
            find_name = login_page.find_element(
                TextBoxPageLocators.NAME_OUTPUT
            ).text

            # Получаем отображённый email
            find_email = login_page.find_element(
                TextBoxPageLocators.EMAIL_OUTPUT
            ).text

            # Получаем отображённый текущий адрес
            find_cur_address = login_page.find_element(
                TextBoxPageLocators.CURRENT_ADDRESS_OUTPUT
            ).text

            # Получаем отображённый постоянный адрес
            find_perm_address = login_page.find_element(
                TextBoxPageLocators.PERMANENT_ADDRESS_OUTPUT
            ).text

        # Шаг 4. Сравниваем ожидаемые и фактические результаты
        with allure.step('Проводим проверки'):
            assert find_name == result_name
            assert find_email == result_email
            assert find_cur_address == result_cur_address
            assert find_perm_address == result_perm_address

    @allure.feature('Тестирование UI text_box ')
    @allure.story('Открытие нужно страницы с поиском элемента в заголовке')
    @allure.title('Простая проверка элементов на странице при открытии')
    def test_text_box_page_is_opened(self, login_page):
        with allure.step('Открытие нужно страницы с поиском элемента в заголовке'):
            text_box_h1 = login_page.find_element(TextBoxPageLocators.TEXT_BOX_H1).text
            text_box_title = login_page.driver.title
            result_text_box = 'Text Box'
        with allure.step('Сравниваем результат title и h1'):
            assert text_box_h1 == result_text_box
            assert text_box_title == result_text_box

    @pytest.mark.parametrize(
        'name, email, cur_address, perm_address',
        [
            (fake.name(), fake.email(), fake.address(), fake.address()
             )
        ]
    )
    @allure.feature('Тестирование UI text_box ')
    @allure.story('Заполнение всех полей. Кириллица. Различные адреса')
    @allure.title('Ввод специальных символов')
    def test_text_box_form_with_special_characters(
            self, login_page, name, email, cur_address, perm_address
    ):
        with allure.step('Находим куда вводит, и вводим переменные'):
            name_filed = login_page.find_element(TextBoxPageLocators.NAME_INPUT)
            name_filed.send_keys(f'@@@@{name}')
            email_field = login_page.find_element(TextBoxPageLocators.EMAIL_INPUT)
            email_field.send_keys(email)
            cur_address_field = login_page.find_element(TextBoxPageLocators.CURRENT_ADDRESS_INPUT)
            cur_address_field.send_keys(cur_address)
            address_field = login_page.find_element(TextBoxPageLocators.PERMANENT_ADDRESS_INPUT)
            address_field.send_keys(perm_address)
            button_filed = login_page.find_element(TextBoxPageLocators.SUBMIT_BUTTON)
            button_filed.click()
        with allure.step('Ожидаем появление нужных элементов на странице'):
            find_name = login_page.wait_element_visible(TextBoxPageLocators.NAME_OUTPUT).text
            find_email = login_page.wait_element_visible(TextBoxPageLocators.EMAIL_OUTPUT).text
            find_cur_address = login_page.wait_element_visible(TextBoxPageLocators.CURRENT_ADDRESS_OUTPUT).text
            find_perm_address = login_page.wait_element_visible(TextBoxPageLocators.PERMANENT_ADDRESS_OUTPUT).text
        with allure.step('Собираем результирующие переменные'):
            result_name = f'Name:@@@@{name}'
            result_email = f'Email:{email}'
            result_cur_address = f'Current Address :{cur_address}'
            result_perm_address = f'Permananet Address :{perm_address}'
        with allure.step('Проверяем заполнение'):
            assert find_name == result_name
            assert find_email == result_email
            assert find_cur_address == result_cur_address
            assert find_perm_address == result_perm_address

    @pytest.mark.parametrize(
        'name, email, cur_address, perm_address',
        [
            (fake.name(), fake.email(), fake.address(), fake.address()
             )
        ]
    )
    @allure.feature('Тестирование UI text_box ')
    @allure.story('Заполнение всех полей. Кириллица. Различные адреса')
    @allure.title('Пытаемся сломать e-mail')
    def test_email_field_invalid_input(self, login_page, name, email, cur_address, perm_address):
        with allure.step('Находим куда вводит, и вводим переменные'):
            name_filed = login_page.find_element(TextBoxPageLocators.NAME_INPUT)
            name_filed.send_keys(f'@@@@{name}')
            email_field = login_page.find_element(TextBoxPageLocators.EMAIL_INPUT)
            email_field.send_keys(f'@@@@{email}')
            cur_address_field = login_page.find_element(TextBoxPageLocators.CURRENT_ADDRESS_INPUT)
            cur_address_field.send_keys(cur_address)
            address_field = login_page.find_element(TextBoxPageLocators.PERMANENT_ADDRESS_INPUT)
            address_field.send_keys(perm_address)
            button_filed = login_page.find_element(TextBoxPageLocators.SUBMIT_BUTTON)
            button_filed.click()
        with allure.step('Ловим сообщение об ошибке'):
            message = login_page.find_element(TextBoxPageLocators.EMAIL_INPUT).get_attribute('validationMessage')
            result_error_massage = f'Введите часть адреса до символа "@". Адрес "@@@@{email}" неполный.'
        with allure.step('Убеждаемся в правильности ошибки'):
            assert message == result_error_massage

    @pytest.mark.parametrize(
        'name, email, cur_address, perm_address',
        [
            ('Ольга Петровна Иванова', 'email@email.ru', '@@@@###СПБ', 'СПБ'),
            ('Ольга Петровна Иванова', 'email@email.ru', '@@@@###СПБ', '@@@@###СПБ')
        ]
    )
    @allure.feature('Тестирование UI text_box ')
    @allure.story('Специальные символы')
    @allure.title('Пытаемся сломать все остальное')
    def test_text_box_form_with_special_characters(self, login_page, name, email, cur_address, perm_address):
        with allure.step('Находим и подставляем'):
            name_filed = login_page.find_element(TextBoxPageLocators.NAME_INPUT)
            name_filed.send_keys(name)
            email_field = login_page.find_element(TextBoxPageLocators.EMAIL_INPUT)
            email_field.send_keys(email)
            cur_address_field = login_page.find_element(TextBoxPageLocators.CURRENT_ADDRESS_INPUT)
            cur_address_field.send_keys(cur_address)
            address_field = login_page.find_element(TextBoxPageLocators.PERMANENT_ADDRESS_INPUT)
            address_field.send_keys(perm_address)
            button_filed = login_page.find_element(TextBoxPageLocators.SUBMIT_BUTTON)
            button_filed.click()
        with allure.step('Определяем нужные элементы'):
            find_name = login_page.find_element(TextBoxPageLocators.NAME_OUTPUT).text
            find_email = login_page.find_element(TextBoxPageLocators.EMAIL_OUTPUT).text
            find_cur_address = login_page.find_element(TextBoxPageLocators.CURRENT_ADDRESS_OUTPUT).text
            find_perm_address = login_page.find_element(TextBoxPageLocators.PERMANENT_ADDRESS_OUTPUT).text
        with allure.step('Собираем результирующие переменные'):
            result_name = f'Name:{name}'
            result_email = f'Email:{email}'
            result_cur_address = f'Current Address :{cur_address}'
            result_perm_address = f'Permananet Address :{perm_address}'
        with allure.step('Сверяем введенные данные с ожидаемыми'):
            assert find_name == result_name
            assert find_email == result_email
            assert find_cur_address == result_cur_address
            assert find_perm_address == result_perm_address

    @allure.feature('Тестирование UI text_box ')
    @allure.story('Проверяем формы на пусто')
    @allure.title('Пустая форма')
    def test_text_box_empty_form_submission(self, login_page):
        with allure.step('Находим и подставляем'):
            name_filed = login_page.find_element(TextBoxPageLocators.NAME_INPUT)
            name_filed.send_keys()
            email_field = login_page.find_element(TextBoxPageLocators.EMAIL_INPUT)
            email_field.send_keys()
            cur_address_field = login_page.find_element(TextBoxPageLocators.CURRENT_ADDRESS_INPUT)
            cur_address_field.send_keys()
            address_field = login_page.find_element(TextBoxPageLocators.PERMANENT_ADDRESS_INPUT)
            address_field.send_keys()
            button_filed = login_page.find_element(TextBoxPageLocators.SUBMIT_BUTTON)
            button_filed.click()
        with allure.step('Определяем нужные элементы'):
            find_name = login_page.find_element(TextBoxPageLocators.NAME_OUTPUT).text
            find_email = login_page.find_element(TextBoxPageLocators.EMAIL_OUTPUT).text
            find_cur_address = login_page.find_element(TextBoxPageLocators.CURRENT_ADDRESS_OUTPUT).text
            find_perm_address = login_page.find_element(TextBoxPageLocators.PERMANENT_ADDRESS_OUTPUT).text
        with allure.step('Собираем результирующие переменные'):
            result_name = 'Name:'
            result_email = 'Email:'
            result_cur_address = 'Current Address :'
            result_perm_address = 'Permananet Address :'
        with allure.step('Смотрим корректность пустых форм'):
            assert find_name == result_name
            assert find_email == result_email
            assert find_cur_address == result_cur_address
            assert find_perm_address == result_perm_address

    @pytest.mark.parametrize(
        'name, email, cur_address, perm_address',
        [
            ('', 'email@email.ru', 'СПБ', 'СПБ'),
            ('Ольга Петровна Иванова', '', 'СПБ', 'СПБ'),
            ('Ольга Петровна Иванова', 'email@email.ru', '', 'СПБ'),
            ('Ольга Петровна Иванова', 'email@email.ru', 'СПб', ''),
        ]
    )
    @allure.feature('Тестирование UI text_box ')
    @allure.story('Заполняем не все поля, четыре итерации')
    @allure.title('Последовательно пропускаем все, кроме емейла при заполнении')
    def test_text_box_form_with_one_empty_field(self, login_page, name, email, cur_address, perm_address):
        with allure.step('Находим и подставляем'):
            name_filed = login_page.find_element(TextBoxPageLocators.NAME_INPUT)
            name_filed.send_keys(name)
            email_field = login_page.find_element(TextBoxPageLocators.EMAIL_INPUT)
            email_field.send_keys(email)
            cur_address_field = login_page.find_element(TextBoxPageLocators.CURRENT_ADDRESS_INPUT)
            cur_address_field.send_keys(cur_address)
            address_field = login_page.find_element(TextBoxPageLocators.PERMANENT_ADDRESS_INPUT)
            address_field.send_keys(perm_address)
            button_filed = login_page.find_element(TextBoxPageLocators.SUBMIT_BUTTON)
            button_filed.click()
        with allure.step('Определяем нужные элементы'):
            find_name = login_page.find_element(TextBoxPageLocators.NAME_OUTPUT).text
            find_email = login_page.find_element(TextBoxPageLocators.EMAIL_OUTPUT).text
            find_cur_address = login_page.find_element(TextBoxPageLocators.CURRENT_ADDRESS_OUTPUT).text
            find_perm_address = login_page.find_element(TextBoxPageLocators.PERMANENT_ADDRESS_OUTPUT).text
        with allure.step('Собираем результирующие переменные'):
            result_name = f'Name:{name}'
            result_email = f'Email:{email}'
            result_cur_address = f'Current Address :{cur_address}'
            result_perm_address = f'Permananet Address :{perm_address}'
        with allure.step('Сверяем введенные данные с ожидаемыми'):
            assert find_name == result_name
            assert find_email == result_email
            assert find_cur_address == result_cur_address
            assert find_perm_address == result_perm_address

    @pytest.mark.parametrize(
        'name, email, cur_address, perm_address, number',
        [
            (fake.name(), fake.email(), fake.address(), fake.address(), 10)
        ]
    )
    @allure.feature('Тестирование UI text_box ')
    @allure.story('Заполнение perm_addr x10')
    @allure.title('Адрес увеличен x10')
    def test_text_box_form_with_long_addresses(self, login_page, name, email, cur_address, perm_address, number):
        with allure.step('Находим и подставляем'):
            name_filed = login_page.find_element(TextBoxPageLocators.NAME_INPUT)
            name_filed.send_keys(name)
            email_field = login_page.find_element(TextBoxPageLocators.EMAIL_INPUT)
            email_field.send_keys(email)
            cur_address_field = login_page.find_element(TextBoxPageLocators.CURRENT_ADDRESS_INPUT)
            cur_address_field.send_keys(cur_address)
            address_field = login_page.find_element(TextBoxPageLocators.PERMANENT_ADDRESS_INPUT)
            address_field.send_keys(perm_address)
            button_filed = login_page.find_element(TextBoxPageLocators.SUBMIT_BUTTON)
            button_filed.click()
        with allure.step('Определяем нужные элементы'):
            find_name = login_page.find_element(TextBoxPageLocators.NAME_OUTPUT).text
            find_email = login_page.find_element(TextBoxPageLocators.EMAIL_OUTPUT).text
            find_cur_address = login_page.find_element(TextBoxPageLocators.CURRENT_ADDRESS_OUTPUT).text
            find_perm_address = login_page.find_element(TextBoxPageLocators.PERMANENT_ADDRESS_OUTPUT).text
        with allure.step('Собираем результирующие переменные'):
            result_name = f'Name:{name}'
            result_email = f'Email:{email}'
            result_cur_address = f'Current Address :{cur_address}'
            result_perm_address = f'Permananet Address :{perm_address}'
        with allure.step('Сверяем введенные данные с ожидаемыми'):
            assert find_name == result_name
            assert find_email == result_email
            assert find_cur_address == result_cur_address
            assert find_perm_address == result_perm_address

