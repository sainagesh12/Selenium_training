# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.makemytrip.com/')
# driver.maximize_window()
# time.sleep(2)
#
# ## closing the login form
# driver.find_element('xpath', '//span[@class="commonModal__close"]').click()
# time.sleep(1)
#
# ## click on the departure
# driver.find_element('xpath', '//span[text() = "Departure"]').click()
# time.sleep(1)
#
# def select_date(month, date):
#     while True:
#         try:
#             driver.find_element('xpath', f'//div[text()="{month}"]/../..//p[text()="{date}"]').click()
#             break
#         except:
#             driver.find_element('xpath', '//span[@aria-label="Next Month"]').click()
#
# select_date('July 2026', 20)

#############################################################################################
# import time
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.makemytrip.com/')
# driver.maximize_window()
# time.sleep(2)
#
# ## close the login form
# driver.find_element('xpath', '//span[@class="commonModal__close"]').click()
# time.sleep(1)
#
# ## click on the departure
# driver.find_element('xpath', '//span[text()="Departure"]').click()
# time.sleep(1)
#
# while True:
#     month = driver.find_element('xpath', '(//div[@class="DayPicker-Caption"])[1]')
#     print(month.text)
#
#     if month.text == 'February 2026':
#         driver.find_element('xpath', '(//p[text()="20"])[1]').click()
#         break
#     else:
#         driver.find_element('xpath', '(//span[@aria-label="Next Month"])').click()


