# Selenium UI Tests

Проект автоматизации UI-тестирования веб-форм с использованием **Python, Selenium WebDriver и Pytest**.

Цель проекта — проверка пользовательских сценариев, корректности заполнения форм, валидации полей и отображения результатов.

## Technologies

<p align="left">
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="45" height="45" alt="Python"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/selenium/selenium-original.svg" width="45" height="45" alt="Selenium"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pytest/pytest-original.svg" width="45" height="45" alt="Pytest"/>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pycharm/pycharm-original.svg" width="45" height="45" alt="PyCharm"/>
</p>

Дополнительные библиотеки:
- **Faker** — генерация тестовых данных.

## Project

В проекте реализованы UI-тесты для проверки веб-форм:

### Login Form
- Проверка авторизации с корректными и некорректными данными.
- Проверка поведения формы при вводе различных значений.

### Text Box
- Заполнение полей формы тестовыми данными.
- Проверка отображения введённых значений после отправки формы.
- Проверка корректности отображения имени, email и адресов.
- Проверка обработки длинных текстовых значений.
- Проверка валидации email.

## Test Automation

В проекте используются следующие возможности Pytest и Selenium:

- **Fixtures** — подготовка браузера и тестовых данных.
- **conftest.py** — хранение общих фикстур для тестов.
- **Faker** — генерация случайных тестовых данных.
- **Selenium WebDriver** — взаимодействие с элементами веб-страниц.
- **Assertions** — проверка ожидаемого результата.
- **XPath и ID** — поиск элементов на странице.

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

Активировать окружение (Windows PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

## Run tests

Запустить все тесты:

```bash
pytest
```

Запустить тесты Text Box:

```bash
pytest test_text_box/test_one_page_text_box.py
```

Запустить отдельный тест:

```bash
pytest test_text_box/test_one_page_text_box.py::test_box_tc_00_02_03_05
```

Запустить тесты с подробным выводом:

```bash
pytest -v
```

## Author

[redrepublics](https://github.com/redrepublics)