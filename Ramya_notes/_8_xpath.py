'''
xpath   :   To locate any web-element on the application uniquely, we go for xpath
            We can locate the elements using attributes, can locate elements using text,
            indexing is possible, can locate dynamically changing elements, backtraversing is possible.
            We can locate any element on the web-application using xpath

            There are 2 types of xpath
            *   absolute xpath  :   Starts from the root of html
                                    We use / to write the absolute xpath
                                    / represents immediate child

            *   relative xpath  :   Doesnot start from the root of html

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
# driver.get(r'C:\Users\Ramya\PycharmProjects\Sel-M15-Aug11\files_\css_selector_dup.html')
# time.sleep(2)
#
# driver.find_element('xpath', 'html/body/input[1]').send_keys('Amit')
# time.sleep(1)
# driver.find_element('xpath', 'html/body/input[2]').send_keys('amit@12345')

###############################################################################

# ## Eg2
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
# driver.find_element('xpath', 'html/body/div/div/div[2]/div[1]/div/div/form/div[1]/input').send_keys('standard_user')
# time.sleep(1)
# driver.find_element('xpath', 'html/body/div/div/div[2]/div[1]/div/div/form/div[2]/input').send_keys('secret_sauce')
# time.sleep(1)
# driver.find_element('xpath', 'html/body/div/div/div[2]/div[1]/div/div/form/input').click()


###############################################################################

'''
attributes  :   //tagname[@attr_name="attr_value"]
'''

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://www.saucedemo.com/')
time.sleep(2)

driver.find_element('xpath', '//input[@id="user-name"]').send_keys('standard_user')
time.sleep(1)
driver.find_element('xpath', '//input[@id="password"]').send_keys('secret_sauce')
time.sleep(1)
driver.find_element('xpath', '//input[@id="login-button"]').click()
time.sleep(3)
driver.find_element('xpath', '//button[@id="react-burger-menu-btn"]').click()
time.sleep(2)
driver.find_element('xpath', '//a[@id="logout_sidebar_link"]').click()

















































































































