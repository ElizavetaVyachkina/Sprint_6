from selenium.webdriver.common.by import By

class Main_Locators:

    ORDER_BUTTON_HEADER = (By.XPATH, '//div[@class = "Header_Nav__AGCXC"]/button[text() = "Заказать"]')
    ORDER_BUTTON_BOTTOM = (By.XPATH, '//div[contains(@class,"Home_Finish")]//button[contains(@class,"Button_Button__ra12g")]')
    YANDEX_LOGO = (By.XPATH, "//img[@alt='Yandex']")
    SCOOTER_LOGO = (By.XPATH, "//img[@alt='Scooter']")
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")
    HOME_HEADER = (By.XPATH, '//div[contains(@class, "Home_Header__iJKdX")]')

    FAQ_SECTION = (By.CLASS_NAME, 'Home_FAQ__3uVm4')
    FAQ_SELECTORS = {
        1: (By.XPATH, '//div[contains(@id,"accordion__heading-0")]'),
        2: (By.XPATH, '//div[contains(@id,"accordion__heading-1")]'),
        3: (By.XPATH, '//div[contains(@id,"accordion__heading-2")]'),
        4: (By.XPATH, '//div[contains(@id,"accordion__heading-3")]'),
        5: (By.XPATH, '//div[contains(@id,"accordion__heading-4")]'),
        6: (By.XPATH, '//div[contains(@id,"accordion__heading-5")]'),
        7: (By.XPATH, '//div[contains(@id,"accordion__heading-6")]'),
        8: (By.XPATH, '//div[contains(@id,"accordion__heading-7")]'),
    }

    FAQ_ANSWER = {
        1: (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-0")]'),
        2: (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-1")]'),
        3: (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-2")]'),
        4: (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-3")]'),
        5: (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-4")]'),
        6: (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-5")]'),
        7: (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-6")]'),
        8: (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-7")]')
    }

   