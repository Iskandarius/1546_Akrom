import time
from time import sleep
from pages.auth_page import AuthPage
from pages.home_page import HomePage


def test_auth_chrome(driver_chrome):
    driver_chrome.get("https://my.proweb.uz/log-in?q=home")
    auth_page = AuthPage(driver_chrome)
    auth_page.enter_phone_number("998977633424")
    time.sleep(1)
    auth_page.click_btn_next()
    auth_page.enter_password("x2MXMH5YXCjmqP")
    time.sleep(1)
    auth_page.click_btn_submit()
    try:
        auth_page.click_btn_session()
        time.sleep(2)
        auth_page.click_btn_finish()
        time.sleep(2)
    except:
        pass
    home_page = HomePage(driver_chrome)
    time.sleep(3)
    # home_page.click_btn_profile()
    # time.sleep(1)
    # home_page.click_btn_exit()
    # time.sleep(1)
    # home_page.click_btn_confirmation()
    home_page.click_btn_group()
    time.sleep(1)
    home_page.click_btn_lessons()
    time.sleep(2)
    home_page.click_btn_choose()
    time.sleep(2)
    # home_page.click_btn_link()
    time.sleep(2)
    home_page.click_btn_fullscreen()
    time.sleep(2)
    home_page.click_btn_play()
    time.sleep(10)



# def test_invalid_auth_chrome(driver_chrome):
#     driver_chrome.get("https://my.proweb.uz/log-in?q=home")
#     auth_page = AuthPage(driver_chrome)
#     auth_page.enter_phone_number("998979999999")
#     time.sleep(1)
#     auth_page.click_btn_next()
#     time.sleep(1)


def test_auth_edge(driver_edge):
    driver_edge.get("https://my.proweb.uz/log-in?q=home")
    auth_page = AuthPage(driver_edge)
    auth_page.enter_phone_number("998977633424")
    time.sleep(1)
    auth_page.click_btn_next()
    auth_page.enter_password("x2MXMH5YXCjmqP")
    time.sleep(1)
    auth_page.click_btn_submit()
    try:
        auth_page.click_btn_session()
        time.sleep(2)
        auth_page.click_btn_finish()
        time.sleep(5)
    except:
        pass
    home_page = HomePage(driver_edge)
    time.sleep(1)
    # home_page.click_btn_profile()
    # time.sleep(1)
    # home_page.click_btn_exit()
    # time.sleep(1)
    # home_page.click_btn_confirmation()
    home_page.click_btn_group()
    time.sleep(1)
    home_page.click_btn_lessons()
    time.sleep(2)
    home_page.click_btn_choose()
    time.sleep(2)
    # home_page.click_btn_link()
    time.sleep(2)
    home_page.click_btn_fullscreen()
    time.sleep(2)
    home_page.click_btn_play()
    time.sleep(10)

# def test_invalid_auth_edge(driver_edge):
#     driver_edge.get("https://my.proweb.uz/log-in?q=home")
#     auth_page = AuthPage(driver_edge)
#     auth_page.enter_phone_number("998979999999")
#     time.sleep(1)
#     auth_page.click_btn_next()
#     time.sleep(1)

# def test_auth_firefox(driver_firefox):
#     driver_firefox.get("https://my.proweb.uz/log-in?q=home")
#     auth_page = AuthPage(driver_firefox)
#     auth_page.enter_phone_number("998977633424")
#     time.sleep(1)
#     auth_page.click_btn_next()
#     auth_page.enter_password("x2MXMH5YXCjmqP")
#     time.sleep(1)
#     auth_page.click_btn_submit()
#     try:
#         auth_page.click_btn_session()
#         time.sleep(2)
#         auth_page.click_btn_finish()
#         time.sleep(5)
#     except:
#         pass
#     home_page = HomePage(driver_firefox)
#     time.sleep(10)
#     home_page.click_btn_profile()
#     time.sleep(1)
#     home_page.click_btn_exit()
#     time.sleep(1)
#     home_page.click_btn_confirmation()
#
# # def test_invalid_auth_firefox(driver_firefox):
# #     driver_firefox.get("https://my.proweb.uz/log-in?q=home")
# #     auth_page = AuthPage(driver_firefox)
# #     auth_page.enter_phone_number("998979999999")
# #     time.sleep(1)
# #     auth_page.click_btn_next()
# #     time.sleep(1)