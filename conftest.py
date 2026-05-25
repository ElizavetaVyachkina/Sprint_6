from selenium import webdriver
from selenium.webdriver.firefox.options import Options
import pytest


@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--window-size=1600,900")
    driver = webdriver.Firefox(options=options)

    yield driver

    driver.quit()


    #@pytest.fixture(scope="function")
#def register_page(driver):
 #   register_page = RegisterPage(driver)
   # register_page.open()
 #   return register_page

#@pytest.fixture(scope="function")
#def login_page(driver):
 #   login_page = LoginPage(driver)
 #   login_page.open()
  #  return login_page

#@pytest.fixture(scope="function")
#def random_credentials():
#    return generate_random_credentials()
