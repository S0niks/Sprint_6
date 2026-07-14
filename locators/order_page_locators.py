from selenium.webdriver.common.by import By


class OrderPageLocators:
    
    # Первая форма
    NAME_INPUT = (By.XPATH, '//input[@placeholder="* Имя"]')
    SURNAME_INPUT = (By.XPATH, '//input[@placeholder="* Фамилия"]')
    ADDRESS_INPUT = (By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]')
    METRO_STATION_INPUT = (By.XPATH, '//input[@placeholder="* Станция метро"]')
    PHONE_INPUT = (By.XPATH, '//input[@placeholder="* Телефон: на него позвонит курьер"]')
    NEXT_BUTTON = (By.XPATH, '//button[text()="Далее"]')

    # Вторая форма
    DELIVERY_DATE_INPUT = (By.XPATH, '//input[@placeholder="* Когда привезти самокат"]')
    RENT_PERIOD_DROPDOWN = (By.XPATH, '//div[text()="* Срок аренды"]')
    RENT_PERIOD_OPTION = (By.XPATH, "//div[@class='Dropdown-option' and text()='{}']")
    BLACK_COLOR_CHECKBOX = (By.ID, "black")
    GREY_COLOR_CHECKBOX = (By.ID, "grey")
    COMMENT_INPUT = (By.XPATH, '//input[@placeholder="Комментарий для курьера"]')
    ORDER_BUTTON_FORM = (By.XPATH, '//div[@class="Order_Buttons__1xGrp"]//button[text()="Заказать"]')

    # Окна подтверждения
    CONFIRM_ORDER_POPUP_TITLE = (By.XPATH, '//div[text()="Хотите оформить заказ?"]')  # если нужен
    YES_BUTTON = (By.XPATH, '//button[text()="Да"]')
    SUCCESS_MESSAGE = (By.XPATH, '//div[text()="Заказ оформлен"]')

    # Станция метро
    METRO_OPTION_TEMPLATE = "//div[@class='Order_Text__2broi' and text()='{}']"