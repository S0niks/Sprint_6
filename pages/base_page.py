import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    @allure.step('Открыть страницу {url}')
    def open(self, url):
        self.driver.get(url)

    @allure.step('Найти элемент {locator}')
    def find_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step('Кликнуть по элементу {locator}')
    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step('Получить текст элемента {locator}')
    def get_text(self, locator):
        return self.find_element(locator).text

    @allure.step('Проскроллить до элемента {locator}')
    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Переключиться на новую вкладку')
    def switch_to_new_window(self):
        self.driver.switch_to.window(self.driver.window_handles[1])
    
    @allure.step('Найти элемент в DOM (без ожидания видимости) {locator}')
    def find_element_present(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))
    

    @allure.step('Поискать элемент (может не существовать) {locator}')
    def find_element_optional(self, locator, timeout=2):
        """Возвращает элемент или None, если не найден за короткое время."""
        try:
            wait = WebDriverWait(self.driver, timeout)
            return wait.until(EC.presence_of_element_located(locator))
        except:
            return None

    @allure.step('Скролл до элемента (принимает WebElement)')
    def scroll_to_element_present(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Клик через JavaScript (принимает WebElement)')
    def js_click(self, element):
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Дождаться кликабельности элемента')
    def wait_for_clickable(self, element):
        self.wait.until(EC.element_to_be_clickable(element))

    @allure.step('Дождаться видимости элемента')
    def wait_for_visibility(self, element):
        self.wait.until(EC.visibility_of(element))

    @allure.step('Дождаться, пока URL содержит {text}')
    def wait_for_url_contains(self, text):
        self.wait.until(lambda d: text in d.current_url)

    @allure.step('Проверить, что URL содержит {text}')
    def is_url_contains(self, text):
        return text in self.driver.current_url
    