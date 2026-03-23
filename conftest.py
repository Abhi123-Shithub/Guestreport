import pytest
from selenium import webdriver
from Configurations.config import BASE_URL
@pytest.fixture()
def driver():
    driver=webdriver.Chrome()
    driver.maximize_window()


    driver.get(BASE_URL)
    print("Opening URL:", driver.current_url)


    yield driver
    driver.quit()








