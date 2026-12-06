# 🧪 UI Test Automation Project

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Selenium-43B02A?style=for-the-badge&logo=selenium&logoColor=white" alt="Selenium">
  <img src="https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="Pytest">
  <img src="https://img.shields.io/badge/Allure-8A2BE2?style=for-the-badge" alt="Allure">
  <img src="https://img.shields.io/badge/Faker-FF9800?style=for-the-badge" alt="Faker">
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git">
  <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub">
</p>

<p align="center">
  <b>Автоматизация UI-тестирования веб-форм на Python</b>
</p>

---

## 📌 О проекте

**UI Test Automation Project** — учебный проект по автоматизации тестирования пользовательского интерфейса веб-приложения.

В проекте реализованы автоматизированные тесты для двух веб-форм:

- 🔐 **Authentication Tests** — проверка функциональности авторизации.
- 📝 **Text Box Tests** — проверка заполнения и отправки текстовой формы.

Основная задача проекта — проверить корректность работы пользовательских сценариев, обработку различных типов входных данных и отображение результатов взаимодействия с веб-страницей.

При разработке используются Python, Selenium WebDriver, Pytest и архитектурный подход Page Object Model.

## 🛠 Технологический стек

| Технология | Назначение |
|---|---|
| Python | Основной язык программирования |
| Selenium WebDriver | Автоматизация действий в браузере |
| Pytest | Организация и запуск тестов |
| Allure | Формирование и просмотр тестовых отчётов |
| Faker | Генерация тестовых данных |
| Page Object Model | Организация структуры автотестов |
| Git | Контроль версий |
| GitHub | Хранение исходного кода |

## 📂 Структура проекта

```text
selenuim_from_ui_form/
│
├── authentication_tests/
│   ├── conftest.py
│   ├── base_page.py
│   ├── login_page_data.py
│   ├── login_page_locators.py
│   └── test_authentication_tests.py
│
├── textbox_tests/
│   ├── conftest.py
│   ├── base_page.py
│   ├── ...
│
├── requirements.txt
└── README.md
```

*В каждом каталоге находятся компоненты и тесты соответствующего набора. Многоточие обозначает остальные файлы каталога.*

## 🔐 Authentication Tests

**Тестируемая страница:**  
[Login Form — открыть страницу авторизации](https://qa-guru.github.io/one-page-form/login.html)

Набор автотестов предназначен для проверки формы авторизации.

### Проверяемые сценарии

| № | Тестовый сценарий | Описание |
|---|---|---|
| 01 | Открытие страницы | Проверка отображения формы авторизации |
| 02 | Успешная авторизация | Вход с корректными логином и паролем |
| 03 | Некорректный логин | Проверка входа с неправильным логином |
| 04 | Некорректный пароль | Проверка входа с неправильным паролем |
| 05 | Неверные учётные данные | Проверка входа с двумя неправильными значениями |
| 06 | Пустые поля | Проверка валидации незаполненной формы |
| 07 | Пустой логин | Проверка отправки формы без логина |
| 08 | Пустой пароль | Проверка отправки формы без пароля |
| 09 | Пробелы в логине | Проверка обработки пробелов |
| 10 | Пробелы в пароле | Проверка обработки пробелов |
| 11 | Выход из аккаунта | Проверка работы кнопки Logout |
| 12 | Повторная авторизация | Проверка возможности повторного входа |

### Основные элементы страницы

- Поле Login.
- Поле Password.
- Кнопка Submit.
- Сообщение об ошибке.
- Приветственное сообщение после успешного входа.
- Кнопка Logout.

### Тестовые данные

Для хранения тестовых данных используется отдельный класс `LoginPageData`.

В нём находятся:
- Корректный логин.
- Корректный пароль.
- Ожидаемое приветственное сообщение.
- Текстовые значения элементов интерфейса.

Локаторы элементов вынесены в `LoginPageLocators`, что позволяет централизованно управлять поиском элементов страницы.

## 📝 Text Box Tests

**Тестируемая страница:**  
[Text Box Form — открыть текстовую форму](https://qa-guru.github.io/one-page-form/text-box.html)

Набор автотестов предназначен для проверки корректности заполнения и отправки текстовой формы.

### Проверяемые сценарии

| Тестовый сценарий | Описание |
|---|---|
| Открытие страницы | Проверка доступности формы |
| Заполнение формы | Проверка ввода данных во все поля |
| Отправка формы | Проверка отправки заполненных данных |
| Проверка результатов | Сравнение введённых и отображённых значений |
| Кириллица | Проверка обработки русскоязычных данных |
| Специальные символы | Проверка обработки специальных символов |
| Пустые значения | Проверка отправки незаполненных полей |
| Длинные значения | Проверка обработки длинного текста |
| Faker | Генерация случайных тестовых данных |

### Используемые тестовые данные

Для формирования тестовых значений применяется библиотека **Faker**.

Она позволяет генерировать различные данные для проверки формы, в том числе имена, электронные адреса и текстовые значения.

Это помогает проверять поведение приложения на разных входных данных, а не только на заранее заданных строках.

## 🏗 Архитектура проекта — Page Object Model

В проекте используется паттерн **Page Object Model (POM)**.

Его основная идея — разделить логику взаимодействия с веб-страницей и сами тестовые сценарии.

### Основные компоненты

| Компонент | Назначение |
|---|---|
| `BasePage` | Базовый класс с общими методами Selenium |
| `LoginPageLocators` | Локаторы элементов страницы авторизации |
| `LoginPageData` | Тестовые данные и ожидаемые значения |
| `conftest.py` | Фикстуры Pytest для подготовки окружения |
| `test_*.py` | Тестовые сценарии |

### Схема взаимодействия компонентов

```mermaid
flowchart TD
    A["Pytest"] --> B["conftest.py"]
    B --> C["WebDriver / Chrome"]
    B --> D["BasePage"]
    D --> E["Locators"]
    D --> F["Web Elements"]
    A --> G["Test Cases"]
    G --> H["Test Data"]
    G --> D
    G --> I["Assertions"]
    I --> J["Allure Report"]
```

### Преимущества POM

- Повторное использование методов.
- Централизованное хранение локаторов.
- Разделение тестовых данных и логики.
- Удобство поддержки и расширения проекта.
- Повышение читаемости тестового кода.

## 🧰 Pytest Fixtures

Для подготовки браузера и тестового окружения используются фикстуры Pytest.

Основные фикстуры:

- `base_url` — возвращает адрес тестируемой страницы.
- `start_get` — запускает Chrome, открывает страницу и закрывает браузер после завершения теста.
- `login_page` — создаёт объект Page Object для взаимодействия со страницей.

Фикстуры позволяют избежать повторения кода настройки браузера в каждом тесте.

## 📊 Allure Reports

Для формирования наглядных отчётов о выполнении тестов используется **Allure**.

Отчёт позволяет анализировать результаты тестирования и просматривать информацию о каждом тестовом сценарии.

### Возможности отчётов

- Общее количество тестов.
- Успешные и упавшие тесты.
- Продолжительность выполнения.
- Результаты отдельных проверок.
- Шаги тестирования, оформленные через `allure.step`.

### Запуск тестов с Allure

```bash
pytest --alluredir=allure-results --clean-alluredir
```

### Просмотр отчёта

```bash
allure serve allure-results
```

*Для просмотра отчёта необходимо, чтобы Allure Commandline был установлен и доступен в PATH.*

## 🚀 Установка и запуск проекта

### 1. Клонирование репозитория

```bash
git clone https://github.com/redrepublics/selenuim_from_ui_form.git
```

### 2. Переход в директорию проекта

```bash
cd selenuim_from_ui_form
```

### 3. Создание виртуального окружения

```bash
python -m venv .venv
```

### 4. Активация виртуального окружения

Для Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 6. Запуск всех тестов

```bash
pytest
```

### 7. Запуск Authentication Tests

```bash
pytest authentication_tests/
```

### 8. Запуск Text Box Tests

```bash
pytest textbox_tests/
```

### 9. Запуск тестов с формированием Allure Results

```bash
pytest --alluredir=allure-results --clean-alluredir
```

### 10. Открытие Allure Report

```bash
allure serve allure-results
```

## 💡 Полученные навыки

В ходе работы над проектом применяются следующие навыки:

- Написание UI-автотестов на Python.
- Работа с Selenium WebDriver.
- Использование Pytest.
- Создание и применение фикстур.
- Параметризация тестовых сценариев.
- Работа с локаторами `By.ID` и `By.XPATH`.
- Использование явных ожиданий Selenium.
- Применение Page Object Model.
- Генерация тестовых данных с помощью Faker.
- Проверка позитивных и негативных сценариев.
- Формирование отчётов с помощью Allure.
- Организация проекта и работа с Git/GitHub.

## 🔗 Ссылки на проект

| Раздел | Ссылка |
|---|---|
| GitHub Repository | [Открыть репозиторий](https://github.com/redrepublics/selenuim_from_ui_form) |
| Authentication Tests | [Открыть каталог](https://github.com/redrepublics/selenuim_from_ui_form/tree/main/authentication_tests) |
| Text Box Tests | [Открыть каталог](https://github.com/redrepublics/selenuim_from_ui_form/tree/main/textbox_tests) |
| Login Form | [Открыть страницу](https://qa-guru.github.io/one-page-form/login.html) |
| Text Box Form | [Открыть страницу](https://qa-guru.github.io/one-page-form/text-box.html) |

## 📚 Документация

- [Python Documentation](https://docs.python.org/3/)
- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Allure Documentation](https://allurereport.org/docs/)
- [Faker Documentation](https://faker.readthedocs.io/)

---

<p align="center">
  <b>UI Test Automation Project</b>
  <br>
  Python · Selenium · Pytest · Allure
  <br><br>
  <i>Практика автоматизации тестирования веб-приложений</i>
</p>