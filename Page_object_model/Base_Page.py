from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)  # thoda stable wait

    # 🔥 Loader / Spinner hatne ka wait
    def wait_for_loader_to_disappear(self):
        try:
            self.wait.until(
                EC.invisibility_of_element_located((By.CLASS_NAME, "spinnerOverlay__inner"))
            )
        except:
            pass  # agar loader na mile to ignore

    # 🔥 Click method (safe click)
    def click(self, locator):
        self.wait_for_loader_to_disappear()  # pehle loader hata
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    # 🔥 Send keys (input field)
    def send_keys(self, locator, text):
        self.wait_for_loader_to_disappear()
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    # 🔥 Text get karne ke liye
    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    # 🔥 Element visible hai ya nahi
    def is_visible(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except:
            return False

    # 🔥 URL wait (navigation ke liye useful)
    def wait_for_url_contains(self, text):
        self.wait.until(EC.url_contains(text))


#class BasePage:
    #def __init__(self,driver):
        #self.driver=driver
        #self.wait=WebDriverWait(driver,10)

    #def click(self,locator):

    # self.wait.until(EC.element_to_be_clickable(locator)).click()
     #self.driver.find_element(*locator).click()

    #def send_keys(self,locator,text):
        #element=self.wait.until(EC.presence_of_element_located(locator))
        ##self.driver.find_element(*locator).click()
        #element.clear()
        #element.send_keys(text)
        ##self.driver.find_element(*locator).send_keys(text)

#def send_keys(self, locator, text):
   # element = self.wait.until(EC.presence_of_element_located(locator))
    #element.click()
    #element.clear()
    #element.send_keys(text)