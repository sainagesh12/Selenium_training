'''
The operations performed using mouse/keyboard, we call it as "low-level Operations"
To perform low-level operations in selenium, we go for ActionChains

We should import ActionChains
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
action_chains --> module
ActionChains --> class
keys --> module
keys --> class

actionchain_obj = ActionChains(driver)
For every actionchain_obj, .perform() is the mandatory operation

'''

import time

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

ac_obj = ActionChains(driver)

'''
Mouse hovering:
move to element is an attribute of ActionChains class, which will perform Mouse Hovering operations
* Locate the web-element
ele = driver.find_element('loc_name', 'loc_value')
* actionchain_obj.move_to_element(ele.).perform()
The control will be hovered to the given element
* For every actionchain_obj, .perform() is the mandatory operation

'''
# driver.get('https://www.myntra.com/')
# time.sleep(2)
#
# men = driver.find_element('xpath', '//a[text()="Men"][1]')
# ac_obj.move_to_element(men).perform()
# time.sleep(1)
#
# kids = driver.find_element('xpath', '//a[text()="Kids"][1]')
# ac_obj.move_to_element(kids).perform()
# time.sleep(1)
#
# genz = driver.find_element('xpath', '//a[text()="Genz"][1]')
# ac_obj.move_to_element(genz).perform()
# time.sleep(1)

##----------------------------------------------------------------------------------------------------------

# driver.get('https://www.myntra.com/')
# time.sleep(2)
#
# for ele in ['men', 'kids', 'genz']:
#     genz = driver.find_element('xpath', f'(//a[text()="{ele}"][1]')
#     ac_obj.move_to_element(var).perform()
#     time.sleep(1)

########################################################################################################################

'''
Double click    :   To double click on the web-element, we have double_click attribute in ActionChains class
'''

# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.common.keys import Keys
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# ac_obj = ActionChains(driver)
#
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
#
# ele1 = driver.find_element('xpath', '//button[text()="Copy Text"]')
# ac_obj.double_click(ele1).perform()
# time.sleep(1)
#
# ele2 = driver.find_element('xpath', '//label[text()="Name:"]')
# ac_obj.double_click(ele2).perform()
# time.sleep(1)

########################################################################################################################
'''
Right click :   
context_click is an attribute of ActionChains class, it will perform right click operation
SYNTAX  :   ac_obj.context_click().perform()
            The above syntax will right click at the start of the application

            ac_obj.context_click(ele).perform()
            The above syntax will right click at that element
'''
# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.common.keys import Keys
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# ac_obj = ActionChains(driver)
#
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
#
# ac_obj.context_click().perform()
# time.sleep(1)
#
# ele = driver.find_element('xpath', '//h2[text()="Dynamic Button"]')
# ac_obj.context_click(ele).perform()
# time.sleep(1)

########################################################################################################################

## scrolling operations

'''
scroll till a specific web-element
'''

# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.common.keys import Keys
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# ac_obj = ActionChains(driver)
#
# driver.get('https://www.myntra.com/')
# time.sleep(2)
#
# ele = driver.find_element('xpath', '//a[text()=" ONLINE SHOPPING "]')
# ac_obj.scroll_to_element(ele).perform()
# time.sleep(1)

##----------------------------------------------------------------------------------------------------------------------
## pagedown-pageup scrolling

# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.common.keys import Keys
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# ac_obj = ActionChains(driver)
#
# driver.get('https://www.myntra.com/')
# time.sleep(2)
#
# ac_obj.send_keys(Keys.PAGE_DOWN).perform()
# time.sleep(1)
# ac_obj.send_keys(Keys.PAGE_DOWN).perform()
# time.sleep(1)
# ac_obj.send_keys(Keys.PAGE_DOWN).perform()
# time.sleep(1)
# ac_obj.send_keys(Keys.PAGE_UP).perform()
# time.sleep(1)
# ac_obj.send_keys(Keys.PAGE_UP).perform()
# time.sleep(1)

##----------------------------------------------------------------------------------------------------------------------
'''
Scroll down till the end of the application and go back to the start
'''

# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.common.keys import Keys
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# ac_obj = ActionChains(driver)
#
# driver.get('https://www.myntra.com/')
#
# ac_obj.send_keys(Keys.END).perform()
# time.sleep(1)
#
# ac_obj.send_keys(Keys.HOME).perform()
# time.sleep(1)

########################################################################################################################

## drag and drop

# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
#
# ele = driver.find_element('xpath', '//h2[text() = "SVG Elements"]')
# ac_obj.scroll_to_element(ele).perform()
# time.sleep(1)
#
# draggable_ele = driver.find_element('xpath', '//div[@id="draggable"]')
# droppable_ele = driver.find_element('xpath', '//div[@id="draggable"]')
#
# ac_obj.drag_and_drop(draggable_ele, droppable_ele).perform()

#######################################################################################################################

# driver.get('https://www.myntra.com/')
# time.sleep(2)

#Scroll down by pixels
# driver.execute_script("window.scrollBy(0, 1500);")

## scroll down till the end of the application
# driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
# time.sleep(1)

## scroll back to the start of the application
# driver.execute_script("window.scrollTo(0, -document.body.scrollHeight);")
# time.sleep(1)

## scroll down till a specific element
# ele = driver.find_element('xpath', '//a[text() = "ONLINE SHOPPING"]')
# driver.execute_script("arguments[0].scrollIntoView(True);", ele)

########################################################################################################################
'''
ANALYZE THE BELOW CODE
'''

# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(2)
#
# driver.find_element('xpath', '//input[@name="firstname"]').send_keys('Harry')
# time.sleep(1)
#
# ac_obj.send_keys(Keys.TAB).perform()        ## The control will shift to the lastname
# time.sleep(1)
# ac_obj.send_keys('Potter').perform()
# time.sleep(2)
#
# ac_obj.send_keys(Keys.BACKSPACE).perform()
# time.sleep(2)
# ac_obj.send_keys(Keys.BACKSPACE).perform()

# ##-------------------------------------------------------------------

# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(2)
#
# fname = driver.find_element('xpath', '//input[@name="firstname"]')
# lname = driver.find_element('xpath', '//input[@name="lastname"]')
#
# fname.send_keys('Harry')
# time.sleep(1)
#
# fname.send_keys(Keys.CONTROL + 'a')         ## select the data
# fname.send_keys(Keys.CONTROL + 'c')         ## copy the data
#
# ac_obj.send_keys(Keys.TAB).perform()        ## switching the control to last name
# lname.send_keys(Keys.CONTROL + 'v')         ## paste the data

##-----------------------------------------------------------------------------------

# ctrl + a
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
# ac_obj.key_down(Keys.CONTROL).send_keys('A').key_up(Keys.CONTROL).perform()

##--------------------------------------------------------------------------------------

## ctrl + backspace
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
# driver.find_element('xpath', '//input[@id="name"]').send_keys('Harry Potter')
# time.sleep(1)
# ac_obj.key_down(Keys.CONTROL).send_keys(Keys.BACKSPACE).key_up(Keys.CONTROL).perform()

##---------------------------------------------------------------------------------------

## shift
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
# driver.find_element('xpath', '//input[@id="name"]').send_keys('harry')
# time.sleep(2)
# ac_obj.key_down(Keys.SHIFT).send_keys('a').perform()

# ##-------------------------------------------------------------------

# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
#
# driver.find_element('xpath', '//input[@id="name"]').send_keys('Harry Potter')
# time.sleep(2)
# ac_obj.send_keys(Keys.TAB).perform()
# time.sleep(2)
# ac_obj.send_keys('harry@gmail.com').perform()

'''
Go to https://crossbrowsertesting.github.io/drag-and-drop.html, perform drag and drop
'''

















