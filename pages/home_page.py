from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


class HomePage:
    def __init__(self, driver):
        self.driver = driver
        # self.btn_profile = (By.CSS_SELECTOR, "#app > div > div.header > div > div.header__avatar > div")
        # self.btn_exit = (By.CSS_SELECTOR, "#app > div > div.inforation > div > div > div:nth-child(6)")
        # self.btn_confirmation = (By.CSS_SELECTOR, "#dialog > div > div > div.material-dialog__window-actions > button:nth-child(2)")
        self.btn_group = (By.CSS_SELECTOR, "#app > div > div.home-content > div > div > div > div > div.home__education > div.home__education-page > div > div:nth-child(2) > div.home-card__bot")
        self.btn_lessons = (By.CSS_SELECTOR, "#tabbar > div > div.tab-header > div.tab-header__wrapper > div:nth-child(2)")
        self.btn_choose = (By.CSS_SELECTOR, "#app > div > div.container.container_mobile > div > div > div.new-lessons_content > div > div:nth-child(4) > div.flex.gap20 > div:nth-child(6) > div.lesson-card > div > div.lesson-card-left > div.lesson-card-left_actions > button")
        #self.btn_link = (By.CSS_SELECTOR, "#app > div > div.home-content > div > div > div > div > div > div.home__calendar-detail-more > div > div.home__calendar-detail-more-item-box > div > button")
        self.btn_fullscreen = (By.CSS_SELECTOR, "#app > div > div.videolesson > div > div:nth-child(2) > div > div:nth-child(3) > div.video-player-proweb > div > div.video-player-proweb__controlls > div.video-player-proweb__controllers > div.video-player-proweb__controllers-right > button.baseicon.baseavatar_fullscreen")
        self.btn_play = (By.CSS_SELECTOR, "#app > div > div.videolesson > div > div:nth-child(2) > div > div:nth-child(3) > div.video-player-proweb > div > div.video-player-proweb__controlls > div.video-player-proweb__controllers > div.video-player-proweb__controllers-left > button")


    # def click_btn_profile(self):
    #     wait = WebDriverWait(self.driver, timeout=10)
    #     wait.until((EC.element_to_be_clickable(self.btn_profile))).click()
    #
    # def click_btn_exit(self):
    #     wait = WebDriverWait(self.driver, timeout=10)
    #     wait.until((EC.element_to_be_clickable(self.btn_exit))).click()
    #
    # def click_btn_confirmation(self):
    #     wait = WebDriverWait(self.driver, timeout=10)
    #     wait.until((EC.element_to_be_clickable(self.btn_confirmation))).click()

    def click_btn_group(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until((EC.element_to_be_clickable(self.btn_group))).click()

    def click_btn_lessons(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until((EC.element_to_be_clickable(self.btn_lessons))).click()

    def click_btn_choose(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until((EC.element_to_be_clickable(self.btn_choose))).click()

    # def click_btn_link(self):
    #     wait = WebDriverWait(self.driver, timeout=10)
    #     wait.until((EC.element_to_be_clickable(self.btn_link))).click()

    def click_btn_fullscreen(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until((EC.element_to_be_clickable(self.btn_fullscreen))).click()

    def click_btn_play(self):
        wait = WebDriverWait(self.driver, timeout=10)
        wait.until((EC.element_to_be_clickable(self.btn_play))).click()
