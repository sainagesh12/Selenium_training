# import time
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://demowebshop.tricentis.com/')
# time.sleep(2)
#
#
# def test_reg_link(self):
#     driver.find_element('xpath', '//a[text()="Register"]').click()
#     time.sleep(1)
#
# def test_gender_button(self):
#     driver.find_element('id', 'gender-male').click()
#
# def test_fname(self):
#     driver.find_element('id', 'FirstName').send_keys('Ram')
#
# def test_lname(self):
#     driver.find_element('id', 'LastName').send_keys('Sharma')
#
# def test_reg_email(self):
#     driver.find_element('id', 'Email').send_keys('ram@gmail.com')
#
# def test_reg_pwd(self):
#     driver.find_element('id', 'Password').send_keys('ram@12345')
#
# def test_confirm_pwd(self):
#     driver.find_element('id', 'ConfirmPassword').send_keys('ram@12345')
#     time.sleep(1)
#
# def test_login_link(self):
#     driver.find_element('xpath', '//a[text()="Log in"]').click()
#     time.sleep(1)
#
# def test_login_email(self):
#     driver.find_element('id', 'Email').send_keys('ram@gmail.com')
#
# def test_login_pwd(self):
#     driver.find_element('id', 'Password').send_keys('ram@12345')
from webbrowser import Chrome


########################################################################################################################

# def outer(func):
#     def wrapper (*args, **kwargs):
#         print("Good morning")
#         func(*args, **kwargs)
#         return wrapper
#
# @outer         ## add = outer(add)
# def add(a, b):
#     print(a + b)
#
# add(10, 20)



# a = 10
#
# def spam():
#     a +=10
#     print(a)
#
# spam()

def launching_browser():
    driver = 'Chrome'
    return driver

res = launching_browser()
print(list(res))
launching_browser
launching_browser()




