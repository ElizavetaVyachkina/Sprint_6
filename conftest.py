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
