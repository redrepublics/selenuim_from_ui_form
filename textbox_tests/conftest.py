import pytest
from selenium import webdriver

from base_page import BasePage


@pytest.fixture
def base_url():
    # Возвращаем URL страницы, с которой будем работать в тестах
    return 'https://qa-guru.github.io/one-page-form/text-box.html'


@pytest.fixture
def start_get(base_url):
    # Создаём экземпляр браузера Chrome
    driver = webdriver.Chrome()

    # Открываем страницу по адресу, полученному из фикстуры base_url
    driver.get(base_url)

    # Передаём управление браузером в тест
    # После завершения теста выполнение продолжится здесь
    yield driver

    # Закрываем браузер после завершения теста
    driver.quit()


@pytest.fixture
def login_page(start_get, base_url):
    # Создаём объект страницы BasePage
    # Передаём в него браузер и URL страницы
    # Теперь в тестах можно использовать методы BasePage
    return BasePage(start_get, base_url)
