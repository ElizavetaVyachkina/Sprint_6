import allure
from pages.order_page import OrderPage
from pages.main_page import MainPage
from locators.main_locators import Main_Locators
from data import TestData
import pytest


class TestOrderPageOrder:
    @allure.title('Проверка оформления заказа через кнопку "Заказать" в хедере')
    @allure.description('Тест проверяет оформление заказа с двумя наборами данных через кнопку "Заказать" в хедере')
    @pytest.mark.parametrize('test_data', [
        TestData.test_data_user1,
        TestData.test_data_user2
    ])
    def test_order_header_button_success(self, driver, test_data):
        order_page = OrderPage(driver)
        main_page = MainPage(driver)
        main_page.open()
        main_page.wait_visibility_of_order_button_in_header()
        main_page.click_on_order_button_in_header()
        order_page.fill_first_form(test_data)
        order_page.fill_second_form(test_data)
        assert order_page.is_success_order_modal_displayed(), "Окно успешного заказа не появилось"

    @allure.title('Проверка оформления заказа через нижнюю кнопку "Заказать"')
    @allure.description('Тест проверяет оформление заказа с двумя наборами данных через нижнюю кнопку "Заказать"')
    @pytest.mark.parametrize('test_data', [
        TestData.test_data_user1,
        TestData.test_data_user2
    ])
    def test_order_bottom_button_success(self, driver, test_data):
        order_page = OrderPage(driver)
        main_page = MainPage(driver)
        main_page.open()
        main_page.scroll_to_order_button_bottom()
        main_page.wait_visibility_of_order_button_bottom()
        main_page.click_on_order_button_bottom()
        order_page.fill_first_form(test_data)
        order_page.fill_second_form(test_data)
        assert order_page.is_success_order_modal_displayed(), "Окно успешного заказа не появилось"

