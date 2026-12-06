import pytest
from selenium import webdriver
from base_page import BasePage


@pytest.fixture
def base_url():
    # Возвращаем URL страницы авторизации,
    # чтобы использовать его в других фикстурах и тестах
    return 'https://qa-guru.github.io/one-page-form/login.html'


@pytest.fixture
def start_get(base_url):
    # Создаём экземпляр браузера Chrome
    driver = webdriver.Chrome()

    # Открываем страницу авторизации в браузере
    driver.get(base_url)

    # Передаём управление тесту вместе с открытым браузером
    yield driver

    # Закрываем браузер после завершения теста,
    # даже если во время теста возникла ошибка
    driver.quit()


@pytest.fixture
def login_page(start_get, base_url):
    # Создаём объект страницы авторизации (Page Object),
    # передавая ему WebDriver и URL страницы
    return BasePage(start_get, base_url)
