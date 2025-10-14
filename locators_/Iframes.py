'''
iframes : The application presents inside another application, we call it as iframe
The tagname of an iframe is always iframe

STEPS TO HANDLE IFRAME
* Locate the frame
* Switch the driver from the parent frame to the child frame
SYNTAX: driver.switch_to.frame(frame)
* Perform the operations in the form
* Once we are done performing the operations inside the frame, we should switch back to the parent_frame

'''

import time

## EG1
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\Sai Nagesh\PycharmProjects\PythonProject\selenium_training\files\iframe.html')
# time.sleep(2)
#
# ## locate the frame
# frame1 = driver.find_element('xpath', '//iframe[@id="FR1"]')
#
# ## Switch the driver from the parent frame to the child frame
# driver.switch_to.frame(frame1)
#
# ## Perform the operations in the frame
# driver.find_element('xpath', '//input[@id="small-searchterms"]').send_keys('books')
# time.sleep(1)
#
# ## switch back to parent frame
# driver.switch_to.parent_frame()
#
# ## Locate frame2
# frame2 = driver.find_element('xpath', '//iframe[@id="FR2"]')
#
# ## Switch the driver from the parent fram to the child frame
# driver.switch_to.frame(frame2)
#
# ## Perform the operations in the frame
# driver.find_element('xpath', '//input[@id="search_form"]').send_keys('Vehicle insurance')
#
# ## switch back to the parent frame
# driver.switch_to.parent_frame()

########################################################################################################################
##Eg2

import time

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains

from Ramya_notes.frames_ import google_frame

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.implicitly_wait(10)
ac_obj = ActionChains(driver)

driver.get('https://www.linkedin.com/')
time.sleep(2)

## locate the google frame
google_frame = driver.find_element('xpath', '//iframe[title="Sign in with Google Button"]')

## switch the driver to the frame
driver.switch_to.frame(google_frame)

## perform the operations inside the frame
driver.find_elements('xpath', '//span[text() = "Continue with Google"]').click()

## switch the driver back to the parent frame
driver.switch_to.parent_frame()
time.sleep(1)

## scroll down until youtube frame is visible
driver.find_element('xpath', '//h2[contains(text(),"Join your colleagues"]')
ac_obj.scroll_to_element(ele)
time.sleep(1)

## locate the youtube frame
youtube_frame = driver.find_element('xpath', '//iframe[@title="Gayatri Iyer: In it to chase my dream | #InItTogether"]')

## switch the driver in the youtube frame
driver.switch_to.frame(youtube_frame)

## perform the operations inside the frame
driver.find_element('xpath', '//button[@title="Play"]').click()

## switch back to the parent frame
driver.switch_to.parent_frame()




