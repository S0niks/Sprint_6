import allure
import pytest
from data import OrderData
from urls import MAIN_URL
from pages.main_page import MainPage
from pages.order_page import OrderPage

@allure.feature('Оформление заказа')
class TestOrder:

    @allure.title('Заказ самоката через верхнюю кнопку')
    @pytest.mark.parametrize('name, surname, address, metro, phone, date, period, color, comment', OrderData.testdata)
    def test_order_top_button(self, driver, name, surname, address, metro, phone, date, period, color, comment):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open(MAIN_URL)
        main_page.accept_cookies()
        main_page.click_order_top()

        order_page.set_name(name)
        order_page.set_surname(surname)
        order_page.set_address(address)
        order_page.select_metro_station(metro)
        order_page.set_phone(phone)
        order_page.click_next()

        order_page.set_delivery_date(date)
        order_page.select_rent_period(period)
        order_page.select_color(color)
        order_page.set_comment(comment)
        order_page.click_order_form()

        order_page.confirm_order()

        assert order_page.is_success_message_displayed(), "Сообщение об успешном создании заказа не отобразилось"

    @allure.title('Заказ самоката через нижнюю кнопку')
    @pytest.mark.parametrize('name, surname, address, metro, phone, date, period, color, comment', OrderData.testdata)
    def test_order_bottom_button(self, driver, name, surname, address, metro, phone, date, period, color, comment):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open(MAIN_URL)
        main_page.accept_cookies()
        main_page.click_order_bottom()

        order_page.set_name(name)
        order_page.set_surname(surname)
        order_page.set_address(address)
        order_page.select_metro_station(metro)
        order_page.set_phone(phone)
        order_page.click_next()

        order_page.set_delivery_date(date)
        order_page.select_rent_period(period)
        order_page.select_color(color)
        order_page.set_comment(comment)
        order_page.click_order_form()

        order_page.confirm_order()

        assert order_page.is_success_message_displayed(), "Сообщение об успешном создании заказа не отобразилось"