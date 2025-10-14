'''
tagname :   We can locate the web-elements using tagname.
            But it will consider only the first occurance

'''

import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://www.instagram.com/')
time.sleep(2)
driver.find_element('tag name', 'input').send_keys('sawan_kumar')
time.sleep(1)
driver.find_element('tag name', 'input').send_keys('sawan@12345')








































