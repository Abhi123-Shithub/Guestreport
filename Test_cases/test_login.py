import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait


#Page_object_model me jo apni Login_Page file h usme jo apni Login naam ki class call/import kri

from Page_object_model.Home_Pages import HomePage
from Page_object_model.Login_Page import Login_Page
from Configurations.config import USERNAME, PASSWORDg


def test_login(driver):
    # 👉 Page objects create
    home = HomePage(driver)
    login = Login_Page(driver)

    # 👉 Step 1: Home page se login page pe jao
    home.click_hotel_login()

    # 👉 Step 2: Login karo
    login.login(USERNAME, PASSWORD)

    # 👉 Step 3: Popup handle (agar aaye)
    try:
        alert = driver.switch_to.alert
        print("Popup:", alert.text)
        alert.accept()
    except:
        print("No popup found")

    # 👉 Step 4: Validation (basic)
    print("current URL", driver.current_url)
    #assert "landing" in driver.current_url or "home" in driver.current_url
    assert "hotel/landing" in driver.current_url, "Login failed: Landing page not loaded"
    print("Login test passed ")










