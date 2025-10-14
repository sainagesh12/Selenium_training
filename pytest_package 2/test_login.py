# import time
# import pytest
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# @pytest.fixture(scope='class')
# def launching_browser():
#     driver = webdriver.Chrome(opts)
#     driver.implicitly_wait(10)
#     driver.get('https://demowebshop.tricentis.com/')
#     time.sleep(2)
#     yield driver
#     driver.close()
#
# ##launching_browser --> driver = webdriver.chrome()
#
# class TestLogin:
#
#     def test_login_link(self, launching_browser):
#         launching_browser.find_element('xpath', '//a[text()="Log in"]').click()
#         time.sleep(2)
#
#     def test_login_email(self, launching_browser):
#         launching_browser.find_element('id', 'Email').send_keys('ram@gmail.com')
#
#     def test_login_pwd(self, launching_browser):
#        launching_browser.find_element('id', 'Password').send_keys('ram@12345')

########################################################################################################################

import time

class TestLogin:

    def test_login_link(self, launching_browser):
        launching_browser.find_element('xpath', '//a[text()="Log in"]').click()
        time.sleep(2)

    def test_login_email(self, launching_browser):
        launching_browser.find_element('id', 'Email').send_keys('ram@gmail.com')

    def test_login_pwd(self, launching_browser):
       launching_browser.find_element('id', 'Password').send_keys('ram@12345')