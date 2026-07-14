import allure
from urls import MAIN_URL
from pages.main_page import MainPage

@allure.feature('Логотипы')
class TestLogo:

    @allure.title('Клик по логотипу Самоката возвращает на главную страницу')
    def test_logo_samokat_redirect(self, driver):
        main_page = MainPage(driver)
        main_page.open(MAIN_URL)
        main_page.accept_cookies()
        main_page.click_order_top()
        main_page.click_logo_samokat()
        assert main_page.is_main_page_opened(), "После клика по логотипу Самоката не открылась главная страница"

    @allure.title('Клик по логотипу Яндекса открывает Дзен в новой вкладке')
    def test_logo_yandex_redirect(self, driver):
        main_page = MainPage(driver)
        main_page.open(MAIN_URL)
        main_page.accept_cookies()
        main_page.click_logo_yandex()
        main_page.switch_to_new_window()
        main_page.wait_for_dzen_url()
        assert main_page.is_dzen_url(), "Не открылась главная страница Дзена в новой вкладке"