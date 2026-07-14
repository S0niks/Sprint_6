from locators.main_page_locators import MainPageLocators
from selenium.webdriver.support import expected_conditions as EC
from locators.logo_locators import LogoLocators
from pages.base_page import BasePage
from urls import MAIN_URL, DZEN_URL
import allure


class MainPage(BasePage):

    @allure.step('Принять куки')
    def accept_cookies(self):
        cookie_btn = self.find_element_optional(MainPageLocators.COOKIE_ACCEPT_BUTTON)
        if cookie_btn:
            cookie_btn.click()

    @allure.step('Нажать на вопрос с индексом {index}')
    def click_question_by_index(self, index):
        locator = MainPageLocators.QUESTION_BUTTONS[index]
        button = self.find_element_present(locator)
        self.scroll_to_element_present(button)
        self.wait_for_clickable(button)
        self.js_click(button)

    @allure.step('Получить текст ответа на вопрос с индексом {index}')
    def get_answer_text_by_index(self, index):
        panel_locator = MainPageLocators.ANSWER_PANELS[index]
        panel = self.find_element_present(panel_locator)
        self.scroll_to_element_present(panel)
        self.wait_for_visibility(panel)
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
        return self.get_current_url().rstrip('/') == MAIN_URL

    
    @allure.step('Дождаться появления URL Дзена')
    def wait_for_dzen_url(self):
        self.wait_for_url_contains(DZEN_URL)

    @allure.step('Проверить, что текущий URL – Дзен')
    def is_dzen_url(self):
        return self.is_url_contains(DZEN_URL)