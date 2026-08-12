import allure
from selenium.webdriver import ActionChains 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

TIMEOUT = 10

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @property
    def url(self):
        return self.driver.current_url
    
    @allure.step("Открыть страницу")
    def open(self):
        self.driver.get(self.URL)
    
    @allure.step("Ожидание элемента {locator} и взаимодействие с ним")
    def wait_for_element(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
    
    @allure.step("Ожидание url")
    def wait_for_url_contains(self, url, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.url_contains(url))
    
    @allure.step("Проверить отображение элемента {locator}")
    def is_element_displayed(self, locator):
        try:
            return self.wait_for_element(locator).is_displayed()
        except:
            return False
    
    @allure.step("Кликнуть по элементу {locator}")
    def click_element(self, locator):
        element = self.wait_for_element(locator)
        element.click()

    @allure.step("Навести курсор на элемент {locator}")
    def hover_over_element(self, locator):
        element = self.wait_for_element(locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(element).perform()

    @allure.step("Прокрутить до элемента {locator}")
    def scroll_to_element(self, locator):
        element = self.wait_for_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Отправить текст '{keys}' в элемент {locator}")
    def send_keys_to_element(self, locator, keys):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(keys)

    @allure.step("Получить текст из элемента {locator}")
    def get_text_from_element(self, locator):
        element = self.wait_for_element(locator)
        return element.text
    
    @allure.step("Отправить текст '{keys}' в элемент {locator} и нажать Enter")
    def send_keys_and_enter(self, locator, keys):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(keys)
        element.send_keys(Keys.ENTER)

    @allure.step('Перейти на другую вкладку')
    def switch_to_next_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

