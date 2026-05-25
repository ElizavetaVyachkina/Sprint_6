from selenium.webdriver.common.by import By

class Order_Locators:

    # Страница "Для кого самокат"
    ORDER_PAGE_TITLE = (By.XPATH, '//div[@class="Order_Header__BZXOb" and text() = "Для кого самокат"]')
    NAME_FIELD = (By.XPATH, '//input[@placeholder="* Имя"]')
    LAST_NAME_FIELD = (By.XPATH, '//input[@placeholder="* Фамилия"]')
    ORDER_ADDRESS = (By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]')
    METRO_FIELD = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_SELECTOR = (By.XPATH, ".//li[@class='select-search__row']")
    METRO_STATION_CHERKIZOVSKAYA = (By.XPATH, "//li[@data-index='1']")
    INPUT_PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    BUTTON_NEXT = (By.XPATH, "//button[text()='Далее' and contains(@class, 'Button_Button__ra12g')]")

    # Страница "Про аренду"
    TITLE_PAGE_RENT_INFO = (By.XPATH, "//div[text()='Про аренду' and contains(@class, 'Order_Header')]")
    INPUT_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    CALENDAR = (By.XPATH, "//div[@class='react-datepicker-popper']")
    CALENDAR_ITEM = (By.XPATH, "//div[contains(@class, 'react-datepicker') and contains(@tabindex, '0')]")
    FIELD_RENTAL_PERIOD = (By.XPATH, ".//div[text()='* Срок аренды']")
    DROPDOWN_ITEM_RENTAL_PERIOD = (By.XPATH, "//div[@class='Dropdown-option' and text()='сутки']")
    CHECKBOX_BLACK_COLOR_SCOOTER = (By.XPATH, "//input[@id='black']")
    COMMENT_FIELD = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    BUTTON_MAKE_ORDER = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]/button[text()='Заказать']")

    # Подтверждение заказа
    BUTTON_YES_CONFIRM_ORDER = (By.XPATH, "//button[text()='Да']")
    BUTTON_CHECK_STATUS_OF_ORDER = (By.XPATH, ".//*[text()='Посмотреть статус']")
    SUCCESS_ORDER_MODAL = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader') and text()='Заказ оформлен']")
