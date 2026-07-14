from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
import allure

class OrderPage(BasePage):

    @allure.step('Заполнить имя: {name}')
    def set_name(self, name):
        self.find_element(OrderPageLocators.NAME_INPUT).send_keys(name)

    @allure.step('Заполнить фамилию: {surname}')
    def set_surname(self, surname):
        self.find_element(OrderPageLocators.SURNAME_INPUT).send_keys(surname)

    @allure.step('Заполнить адрес: {address}')
    def set_address(self, address):
        self.find_element(OrderPageLocators.ADDRESS_INPUT).send_keys(address)

    @allure.step('Выбрать станцию метро: {station}')
    def select_metro_station(self, station):
        # Кликаем по полю "Станция метро", чтобы открылся список
        self.click_element(OrderPageLocators.METRO_STATION_INPUT)
        # Формируем локатор нужной станции по шаблону
        metro_option = (
            By.XPATH,
            OrderPageLocators.METRO_OPTION_TEMPLATE.format(station)
        )
        # Ждём, когда элемент появится, и кликаем
        self.click_element(metro_option)

    @allure.step('Заполнить телефон: {phone}')
    def set_phone(self, phone):
        self.find_element(OrderPageLocators.PHONE_INPUT).send_keys(phone)

    @allure.step('Нажать кнопку "Далее"')
    def click_next(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step('Заполнить дату доставки: {date}')
    def set_delivery_date(self, date):
        self.find_element(OrderPageLocators.DELIVERY_DATE_INPUT).send_keys(date)
        # Закрываем календарь кликом на кнопку "Заказать" (она видна)
        self.click_element(OrderPageLocators.ORDER_BUTTON_FORM)

    @allure.step('Выбрать срок аренды: {period}')
    def select_rent_period(self, period):
        self.click_element(OrderPageLocators.RENT_PERIOD_DROPDOWN)
        # Формируем локатор для конкретного срока
        option_locator = (
            OrderPageLocators.RENT_PERIOD_OPTION[0],
            OrderPageLocators.RENT_PERIOD_OPTION[1].format(period)
        )
        self.click_element(option_locator)

    @allure.step('Выбрать цвет: {color}')
    def select_color(self, color):
        if color == 'black':
            self.click_element(OrderPageLocators.BLACK_COLOR_CHECKBOX)
        elif color == 'grey':
            self.click_element(OrderPageLocators.GREY_COLOR_CHECKBOX)

    @allure.step('Заполнить комментарий: {comment}')
    def set_comment(self, comment):
        if comment:
            self.find_element(OrderPageLocators.COMMENT_INPUT).send_keys(comment)

    @allure.step('Нажать "Заказать" в форме')
    def click_order_form(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON_FORM)

    @allure.step('Подтвердить заказ в модальном окне')
    def confirm_order(self):
        self.click_element(OrderPageLocators.YES_BUTTON)

    @allure.step('Проверить, что появилось сообщение "Заказ оформлен"')
    def is_success_message_displayed(self):
        return self.find_element(OrderPageLocators.SUCCESS_MESSAGE).is_displayed()