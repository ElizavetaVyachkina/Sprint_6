import allure
from pages.order_page import OrderPage
from pages.main_page import MainPage
from locators.main_locators import Main_Locators
from data import TestData
import pytest


class TestOrderPageOrder:
    @allure.title('Проверка флоу позитивного сценария оформления заказа')
    @allure.description('Тест проверяет оформление заказа с двумя наборами данных через разные точки входа')
    @pytest.mark.parametrize('button, test_data', [
        (Main_Locators.ORDER_BUTTON_HEADER, TestData.test_data_user1),
        (Main_Locators.ORDER_BUTTON_BOTTOM, TestData.test_data_user2)
    ])
    def test_order_all_fields_success(self, driver, button, test_data):
        order_page = OrderPage(driver)
        main_page = MainPage(driver)
        main_page.open()
        if button == Main_Locators.ORDER_BUTTON_BOTTOM:
            order_page.scroll_to_order_button_bottom()
        order_page.wait_for_element(button)
        order_page.click_element(button)
        order_page.fill_first_form(test_data)
        order_page.fill_second_form(test_data)
        assert order_page.is_success_order_modal_displayed(), "Окно успешного заказа не появилось"

