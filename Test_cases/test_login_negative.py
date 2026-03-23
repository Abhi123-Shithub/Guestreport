from selenium.webdriver.support import expected_conditions as EC

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from Page_object_model.Home_Pages import HomePage
from Page_object_model.Login_Page import Login_Page

@pytest.mark.parametrize("username,password", [ ("wrong", "wrong"),("", ""),("1234567890", ""),("", "password"),])
def test_login_negative(driver,username,password):
    #driver.get("https://test.guestreport.in/hotellogin")
    home = HomePage(driver)
    home.click_hotel_login()
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.XPATH, "//input[contains(@placeholder,'मोबाइल')]"))
    )
    login=Login_Page(driver)


    login.login(username,password)
    msg=login.get_error_message()
    print("Error message:", msg)
    assert  "गलत" in msg

    #assert "invalid login" in driver.page_source.lower() or "required" in driver.page_source

