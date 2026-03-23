import time

from selenium.webdriver.common.by import By
from Page_object_model.Base_Page import BasePage
#Page_object_model is our package in which .Base_Page is my pythonfile and BasePage is our class which we r importing

class HomePage(BasePage):

    Hotel_Login_Btn=(By.XPATH,"//button[text()=' Hotel Login ']")


    def click_hotel_login(self):
     time.sleep(5)
     self.click(self.Hotel_Login_Btn)
     time.sleep(10)

