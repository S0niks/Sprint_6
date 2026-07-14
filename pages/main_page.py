from locators.main_page_locators import MainPageLocators
from selenium.webdriver.support import expected_conditions as EC
from locators.logo_locators import LogoLocators
from pages.base_page import BasePage
from urls import MAIN_URL
import allure


class MainPage(BasePage):

    @allure.step('Принять куки')
    def accept_cookies(self):
        try:
            cookie_btn = self.driver.find_element(*MainPageLocators.COOKIE_ACCEPT_BUTTON)
            cookie_btn.click()
        except:
            pass

    @allure.step('Нажать на вопрос с индексом {index}')
    def click_question_by_index(self, index):
        locator = MainPageLocators.QUESTION_BUTTONS[index]
        button = self.find_element_present(locator)  # ищем в DOM без ожидания видимости
        self.driver.execute_script("arguments[0].scrollIntoView();", button)
        # Ждем кликабельности, затем кликаем через
        self.wait.until(EC.element_to_be_clickable(button))
        self.driver.execute_script("arguments[0].click();", button)

    @allure.step('Получить текст ответа на вопрос с индексом {index}')
    def get_answer_text_by_index(self, index):
        panel_locator = MainPageLocators.ANSWER_PANELS[index]
        # Ищем панель в DOM, скроллим к ней
        panel = self.find_element_present(panel_locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", panel)
        # Ждем, пока ответ станет видимым
        self.wait.until(EC.visibility_of(panel))
        return panel.text

    @allure.step('Нажать кнопку "Заказать" вверху')
    def click_order_top(self):
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_TOP)
        self.click_element(MainPageLocators.ORDER_BUTTON_TOP)

    @allure.step('Нажать кнопку "Заказать" внизу')
    def click_order_bottom(self):
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_BOTTOM)
        self.click_element(MainPageLocators.ORDER_BUTTON_BOTTOM)

    @allure.step('Клик по логотипу Самоката')
    def click_logo_samokat(self):
        self.click_element(LogoLocators.LOGO_SAMOKAT)

    @allure.step('Клик по логотипу Яндекса')
    def click_logo_yandex(self):
        self.click_element(LogoLocators.LOGO_YANDEX)

    @allure.step('Проверить, что открыта главная страница Самоката')
    def is_main_page_opened(self):
        # Сравниваем текущий URL без завершающего слеша с ожидаемым
        return self.driver.current_url.rstrip('/') == MAIN_URL

    
    @allure.step('Нажать на вопрос: {question_text}')
    def click_question(self, question_text):
        locator = (
            MainPageLocators.QUESTION_ITEM[0],
            MainPageLocators.QUESTION_ITEM[1].format(question_text=question_text)
        )
        # Ищем вопрос без требования видимости
        question_block = self.find_element_present(locator)
        # Скроллим весь блок вопроса
        self.driver.execute_script("arguments[0].scrollIntoView();", question_block)
        # Ищем кнопку внутри ( видимую)
        button = question_block.find_element(*MainPageLocators.QUESTION_BUTTON)
        # Клик через JavaScript, чтобы избежать перекрытия
        self.driver.execute_script("arguments[0].click();", button)

    @allure.step('Получить текст ответа на вопрос: {question_text}')
    def get_answer_text(self, question_text):
        locator = (
            MainPageLocators.QUESTION_ITEM[0],
            MainPageLocators.QUESTION_ITEM[1].format(question_text=question_text)
        )
        # Сначала ищем вопрос по присутствию, скроллим
        question_block = self.find_element_present(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", question_block)
        # Ищем ответ внутри (после скролла - видим)
        answer = question_block.find_element(*MainPageLocators.ANSWER_PANEL)
        # Ждем, пока ответ станет видимым (анимация)
        self.wait.until(EC.visibility_of(answer))
        return answer.text