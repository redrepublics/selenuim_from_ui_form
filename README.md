# Selenium UI Tests

Автоматизация UI-тестирования веб-форм с использованием Python, Selenium и Pytest.

## Technologies

<p align="left">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="45" height="45" alt="Python"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/selenium/selenium-original.svg" width="45" height="45" alt="Selenium"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pytest/pytest-original.svg" width="45" height="45" alt="Pytest"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pycharm/pycharm-original.svg" width="45" height="45" alt="PyCharm"/>
</p>

## Project

В проекте реализованы UI-тесты для проверки:

- Login Form — авторизация с корректными и некорректными данными.
- Text Box — заполнение формы и проверка отображаемых результатов.

## Installation

Клонировать репозиторий:

```bash
git clone https://github.com/redrepublics/selenuim_from_ui_form.git
```

Перейти в папку проекта:

```bash
cd selenuim_from_ui_form
```

Создать виртуальное окружение:

```bash
python -m venv .venv
```

Активировать окружение (Windows):

```bash
.venv\Scripts\activate
```

Установить зависимости:

```bash
pip install selenium pytest Faker
```

## Run tests

Запустить все тесты:

```bash
pytest
```

Запустить тесты конкретного файла:

```bash
pytest test_text_box/test_one_page_text_box.py
```

## Author

[redrepublics](https://github.com/redrepublics)