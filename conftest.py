import pytest
from selenium import webdriver

@pytest.fixture(scope='function')
def driver():
    firefox_options = webdriver.FirefoxOptions()
    driver = webdriver.Firefox(options=firefox_options)
    driver.maximize_window()
    yield driver
    driver.quit()