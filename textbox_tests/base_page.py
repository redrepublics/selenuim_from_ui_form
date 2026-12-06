from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:

    def __init__(self, driver, base_url):
        # Сохраняем экземпляр браузера и базовый URL страницы
        self.driver = driver
        self.base_url = base_url

        # Создаём явное ожидание: Selenium будет ждать до 10 секунд
        self.wait = WebDriverWait(driver, 10)

    def open_page(self):
        # Открываем страницу по адресу, который передали при создании объекта
        self.driver.get(self.base_url)

    def find_element(self, locator):
        # Находим элемент на странице по переданному локатору
        # *locator распаковывает кортеж, например (By.ID, 'userName')
        return self.driver.find_element(*locator)

    def wait_element_visible(self, locator):
        # Ожидаем, пока элемент появится на странице и станет видимым
        # Если элемент не станет видимым за 10 секунд, Selenium вызовет TimeoutException
        return self.wait.until(EC.visibility_of_element_located(locator))