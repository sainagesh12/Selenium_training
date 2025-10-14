'''
link text   :   The text present between the anchor tag, we call it as link text.
                To locate the link text, we use "link text" locator

'''
import time

# ## Eg1
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.myntra.com/')
# time.sleep(2)
#
# driver.find_element('link text', 'Men').click()
# time.sleep(2)
# driver.find_element('link text', 'Beauty').click()
# time.sleep(2)
# driver.find_element('link text', 'Genz').click()

########################################################################################################

##Eg2

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://www.ajio.com/')
time.sleep(2)

driver.find_element('link text', 'MEN').click()
time.sleep(2)
driver.find_element('link text', 'WOMEN').click()































































