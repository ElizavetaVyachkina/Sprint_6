import allure
from locators.order_locators import Order_Locators
from locators.main_locators import Main_Locators
from pages.base_page import BasePage
from data import TestData
from url import MAIN_URL

class OrderPage(BasePage):

    URL = MAIN_URL

    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(self.URL)

    @allure.step('Прокрутить до кнопки "Заказать" внизу страницы')
    def scroll_to_order_button_bottom(self):
        self.scroll_to_element(Main_Locators.ORDER_BUTTON_BOTTOM)

    @allure.step('Нажать на кнопку "Заказать" в хедере')
    def click_order_button_header(self):
        self.click_element(Main_Locators.ORDER_BUTTON_HEADER)


    @allure.step('Заполнение первой части формы (Для кого самокат)')
    def fill_first_form(self, test_data):
        self.wait_for_element(Order_Locators.NAME_FIELD)
        self.click_element(Order_Locators.NAME_FIELD)
        self.send_keys_to_element(Order_Locators.NAME_FIELD, test_data[0])
        self.click_element(Order_Locators.LAST_NAME_FIELD)
        self.send_keys_to_element(Order_Locators.LAST_NAME_FIELD, test_data[1])
        self.click_element(Order_Locators.ORDER_ADDRESS)
        self.send_keys_to_element(Order_Locators.ORDER_ADDRESS, test_data[2])
        self.click_element(Order_Locators.METRO_FIELD)
        self.send_keys_to_element(Order_Locators.METRO_FIELD, test_data[3])
        self.click_element(Order_Locators.METRO_SELECTOR)
        self.click_element(Order_Locators.INPUT_PHONE)
        self.send_keys_to_element(Order_Locators.INPUT_PHONE, test_data[4])
        self.click_element(Order_Locators.BUTTON_NEXT)

    @allure.step('Заполнение второй части формы (Про аренду)')
    def fill_second_form(self, test_data):
        self.wait_for_element(Order_Locators.INPUT_DATE)
        self.click_element(Order_Locators.INPUT_DATE)
        self.send_keys_and_enter(Order_Locators.INPUT_DATE, test_data[5])
        self.click_element(Order_Locators.FIELD_RENTAL_PERIOD)
        self.click_element(Order_Locators.DROPDOWN_ITEM_RENTAL_PERIOD)
        self.click_element(Order_Locators.CHECKBOX_BLACK_COLOR_SCOOTER)
        self.click_element(Order_Locators.COMMENT_FIELD)
        self.send_keys_to_element(Order_Locators.COMMENT_FIELD, test_data[6])
        self.click_element(Order_Locators.BUTTON_MAKE_ORDER)
        self.wait_for_element(Order_Locators.BUTTON_YES_CONFIRM_ORDER)
        self.click_element(Order_Locators.BUTTON_YES_CONFIRM_ORDER)

    @allure.step('Проверить отображение сообщения об успешном создании заказа')
    def is_success_order_modal_displayed(self):
        return self.is_element_displayed(Order_Locators.SUCCESS_ORDER_MODAL)
    
    @allure.step('Проверить отображение кнопки "Посмотреть статус"')
    def check_displaying_of_button_check_status_of_order(self):
        return self.is_element_displayed(Order_Locators.BUTTON_CHECK_STATUS_OF_ORDER)