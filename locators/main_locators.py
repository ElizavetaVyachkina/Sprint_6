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

    #QUESTION_1 = (By.XPATH, '//div[contains(@id,"accordion__heading-8")]')
    #ANSWER_1 = (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-8")]')
    
    #QUESTION_2 = (By.XPATH, '//div[contains(@id,"accordion__heading-9")]')
    #ANSWER_2 = (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-9")]')
    
    #QUESTION_3 = (By.XPATH, '//div[contains(@id,"accordion__heading-10")]')
    #ANSWER_3 = (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-10")]')
    
    #QUESTION_4 = (By.XPATH, '//div[contains(@id,"accordion__heading-11")]')
    #ANSWER_4 = (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-11")]')
    
    #QUESTION_5 = (By.XPATH, '//div[contains(@id,"accordion__heading-12")]')
    #ANSWER_5 = (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-12")]')
    
   # QUESTION_6 = (By.XPATH, '//div[contains(@id,"accordion__heading-13")]')
  #  ANSWER_6 = (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-13")]')
    
   # QUESTION_7 = (By.XPATH, '//div[contains(@id,"accordion__heading-14")]')
   # ANSWER_7 = (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-14")]')
#
  #  QUESTION_8 = (By.XPATH, '//div[contains(@id,"accordion__heading-15")]')
  #  ANSWER_8 = (By.XPATH, '//div[contains(@aria-labelledby,"accordion__heading-15")]')