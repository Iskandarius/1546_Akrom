from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

class AuthPage:
    def __init__(self, driver):
        self.driver = driver
        self.phone_number = (By.CSS_SELECTOR, "#app > div > div > div > div.log-in__container > div > div.log-in__newContent-right > div > div.log-in__newContent-right-block-wrap > form > div.log-in__newContent-right-block-center > div > label")
        self.btn_next = (By.CSS_SELECTOR, "#app > div > div > div > div.log-in__container > div > div.log-in__newContent-right > div > div.log-in__newContent-right-block-wrap > form > div.log-in__newContent-right-block-bot > button")
        self.password = (By.CSS_SELECTOR, "#app > div > div > div > div.log-in__container > div > div.log-in__newContent-right > div > div.log-in__newContent-right-block-wrap > form > div.log-in__newContent-right-block-center.log-in__newContent-right-block-center-checkpass > div.log-in__newContent-right-block-center-inp > label > input")
        self.btn_submit = (By.CSS_SELECTOR, "#app > div > div > div > div.log-in__container > div > div.log-in__newContent-right > div > div.log-in__newContent-right-block-wrap > form > div.log-in__newContent-right-block-bot > button")
        self.btn_session = (By.CSS_SELECTOR, "#dialog > div > div > div > div.material-dialog__window-body.material-dialog__window-body_modify > div > div:nth-child(4)")
        self.btn_finish = (By.CSS_SELECTOR, "#dialog > div > div > div > div.material-dialog__window-body.material-dialog__window-body_modify > div > div:nth-child(4) > div.drop-down-component__content > div.sessions__item-content > button")


    def enter_phone_number(self, phone_number):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until(EC.presence_of_element_located((self.phone_number))).send_keys("998909244704")


    def click_btn_next(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until((EC.element_to_be_clickable(self.btn_next))).click()


    def enter_password(self, password):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until(EC.presence_of_element_located((self.password))).send_keys("Umida@123")


    def click_btn_submit(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until((EC.element_to_be_clickable(self.btn_submit))).click()


    def click_btn_session(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until((EC.element_to_be_clickable(self.btn_session))).click()


    def click_btn_finish(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until((EC.element_to_be_clickable(self.btn_finish))).click()


