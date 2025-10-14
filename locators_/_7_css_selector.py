'''
css selector  :  To locate the web-elements using any attribute, we go for css selector
        SYNTAX : tagname[attr_name="attr_value"]00

DRAWBACKS:
* Indexing is not possible
Incase of multiple occurances, css selector will always consider the first occurance.
* Cannot locate text using css selector
* Backtraversing is not possible
 '''

##Eg1

# import time
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.saucedemo.com/')
# time.sleep(2)
#
# driver.find_element('css selector', 'input[placeholder="Username"]').send_keys('standard_user')
# time.sleep(1)
# driver.find_element('css selector', 'input[type="password"]').send_keys('secret_sauce')
# time.sleep(1)
# driver.find_element('css selector', 'input[value="Login"]').click()
# time.sleep(3)
# driver.find_element('css selector', 'button[id="react-burger-menu-btn"]').click()
# time.sleep(2)
# driver.find_element('css selector', 'a[id="logout_sidebar_link"]').click()

################################################################################################

# ##Eg2
#
# import time
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep
#
# driver.find_element('css selector', 'input[name="firstname"]').send_keys('Nagesh')
# time.sleep
#
# driver.find_element('css selector', 'input[name="lastname"]').send_keys('Kolagani')
# time.sleep
#
# driver.find_element('css selector', 'input[name="reg_email__"]').send_keys('nagesh@gmail.com')
# time.sleep
#
# driver.find_element('css selector', 'input[type="password"]').send_keys('nagesh@1234')
# time.sleep

##################################################################################################

##Eg3

import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://www.facebook.com/r.php?entry_point=login')
time.sleep(3)

driver.find_element('css selector', 'input[type="text"]').send_keys('Harry')
time.sleep(1)
driver.find_element('css selector', 'input[type="text"]').send_keys('Potter')
time.sleep(1)

## Both the values will be filled in the same textbox.
## Incase of multiple occurances, css selector will always consider the first occurance.