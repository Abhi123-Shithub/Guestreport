import time

from selenium.webdriver.support.wait import WebDriverWait

from Page_object_model.Base_Page import BasePage
from selenium.webdriver.common.by import By

class Login_Page(BasePage):


        #Mobile_Input=(By.ID,"mobileNumber")
        Mobile_Input=((By.XPATH, "//input[contains(@placeholder,'मोबाइल')]"))

        Password_Input=(By.ID,"Password")
        Password_Input=(By.XPATH, "//input[@type='password']")
        LOGIN_BTN=(By.XPATH, "//button[.//span[text()='LOGIN']]")
        Error_Msg=(By.CSS_SELECTOR,".p-toast-detail")

        def enter_mobile_number(self,mobile_number):

            self.send_keys(self.Mobile_Input,mobile_number)


        def enter_password(self,password):
            self.send_keys(self.Password_Input,password)



        def click_login(self):
            self.click(self.LOGIN_BTN)


        def login(self ,mobile_number,password):
            self.enter_mobile_number(mobile_number)
            time.sleep(10)
            self.enter_password(password)
            time.sleep(10)
            self.click_login()
            time.sleep(10)


        def get_error_message(self):
            wait=WebDriverWait(self.driver,10)
            return wait.until()


            EC.presence_of_element_located(self.Error_Msg).text()































   #import time
#class Login:

   # textbox_Hotel_login_button="//button[text()=' Hotel Login ']"
   # textbox_mobile_number_id="mobileNumber"
    #textbox_password_xpath="//input[@type='password']"
   # textbox_login_button_xpath="//input[@type='submit']"

    #def __init__(self,driver):
       # self.driver = driver


    #def clickHotellogin(self):
       # self.driver.find_element_by_xpath(self.textbox_Hotel_login_button).click()
    #time.sleep(5)

    #def setMobilenumber(self,mobilenumber):
       # self.driver.find_element_by_id(self.textbox_mobile_number_id).send_keys(mobilenumber)
    #time.sleep(5)

    #def setPassword(self,password):
       # self.driver.find_element_by_xpath(self.textbox_password_xpath).send_keys(password)
   # time.sleep(5)
   # def clickLogin(self):
        #self.driver.find_element_by_xpath(self.textbox_login_button_xpath).click()
   # time.sleep(5)#