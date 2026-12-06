from selenium.webdriver.support.ui import WebDriverWait


class BasePage:

    def __init__(self, driver, base_url):
        # Сохраняем WebDriver, чтобы использовать его в методах страницы
        self.driver = driver

        # Создаём явное ожидание: Selenium будет ждать появления нужных условий
        # не более 10 секунд
        self.wait = WebDriverWait(driver, 10)

        # Сохраняем базовый URL страницы, чтобы использовать его при открытии
        self.base_url = base_url

    def open_page(self):
        # Открываем страницу в браузере по сохранённому URL
        self.driver.get(self.base_url)

    def find_element(self, locator):
        # Находим элемент на странице по переданному локатору
        # *locator распаковывает кортеж, например (By.ID, 'login-input'),
        # в два аргумента метода find_element
        return self.driver.find_element(*locator)
