import allure
from locators.main_locators import Main_Locators
from url import MAIN_URL, DZEN_URL
from pages.base_page import BasePage


class MainPage(BasePage):

    URL = MAIN_URL

    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(self.URL)
    
    @allure.step('Подождать прогрузки кнопки "Заказать" в хэдере')
    def wait_visibility_of_order_button_in_header(self):
        self.wait_for_element(Main_Locators.ORDER_BUTTON_HEADER)

    @allure.step('Кликнуть по кнопке "Заказать" в хэдере')
    def click_on_order_button_in_header(self):
        self.click_element(Main_Locators.ORDER_BUTTON_HEADER)

    @allure.step('Прокрутить до кнопки "Заказать" внизу страницы')
    def scroll_to_order_button_bottom(self):
        self.scroll_to_element(Main_Locators.ORDER_BUTTON_BOTTOM)

    @allure.step('Подождать прогрузки кнопки "Заказать" внизу страницы')
    def wait_visibility_of_order_button_bottom(self):
        self.wait_for_element(Main_Locators.ORDER_BUTTON_BOTTOM)    

    @allure.step('Кликнуть по кнопке "Заказать" внизу страницы')
    def click_on_order_button_bottom(self):
        self.click_element(Main_Locators.ORDER_BUTTON_BOTTOM)

    @allure.step('Подождать прогрузки лого "Яндекс"в хэдере')
    def wait_visability_of_header_logo_yandex(self):
        self.wait_for_element(Main_Locators.YANDEX_LOGO)

    @allure.step('Подождать прогрузки лого "Самокат"в хэдере')
    def wait_visability_of_header_logo_scooter(self):
        self.wait_for_element(Main_Locators.SCOOTER_LOGO)

    @allure.step('Кликнуть по части лого Яндекс')
    def click_on_logo_yandex(self):
        self.click_element(Main_Locators.YANDEX_LOGO)

    @allure.step('Кликнуть по части лого Самокат')
    def click_on_logo_scooter(self):
        self.click_element(Main_Locators.SCOOTER_LOGO)

    @allure.step('Проскроллить до секции "Вопросы о важном"')
    def scroll_to_faq_section(self):
        self.scroll_to_element(Main_Locators.FAQ_SECTION)

    @allure.step('Дождаться загрузки нужного номера вопроса в секции "Вопросы о важном"')
    def wait_visibility_of_faq_items(self, number):
        self.wait_for_element(Main_Locators.FAQ_SELECTORS[number])

    @allure.step('Кликнуть на нужный номер вопроса в секции "Вопросы о важном"')
    def click_on_faq_items(self, number):
        self.click_element(Main_Locators.FAQ_SELECTORS[number])

    @allure.step('Дождаться загрузки ответа в секции "Вопросы о важном"')
    def wait_visibility_of_faq_answer(self, number):
        self.wait_for_element(Main_Locators.FAQ_ANSWER[number])

    @allure.step('Получить текст нужного номера ответа из секции "Вопросы о важном"')
    def get_displayed_text_from_faq_answer(self, number):
        return self.get_text_from_element(Main_Locators.FAQ_ANSWER[number])
    
    @allure.step('Дождаться заголовка главной страницы')
    def wait_visibility_of_home_header(self):
        self.wait_for_element(Main_Locators.HOME_HEADER)
        
    @allure.step('Проверить отображение главного заголовка на главной странице')
    def is_main_header_displayed(self):
        return self.is_element_displayed(Main_Locators.HOME_HEADER)
    
    @allure.step("Ожидание перехода на страницу dzen.ru")
    def wait_for_url_contains_dzen(self):
        self.wait_for_url_contains(DZEN_URL)
    
    