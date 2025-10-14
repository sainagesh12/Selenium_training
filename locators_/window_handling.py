import time

# ##Eg1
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
# # clicking on google+(element is present at the footer of the application)
# driver.find_element('xpath', '//a[text() = "Google+"]').click()   ## opens in new tab
# time.sleep(1)
#
# ## Initialize window_handles
# handles = driver.window_handles
# print(handles)         ##[parent_window, child_window]
#
# ## handles[0] --> parent_window
# ## handles[1] --> child_window
#
# ## switching the driver from the parent window to the child window
# driver.switch_to.window(handles[1])
# time.sleep(1)
#
# ## performing the operations in the child window
# driver.find_element('xpath', '//input[@placeholder="Search blog"]').send_keys('Google pixel 10')
# time.sleep(1)
#
# ## switch back to the parent window
# driver.switch_to.window(handles[0])
# time.sleep(1)
#
# ## clicking on youtube
# driver.find_element('xpath', '//a[text() = "YouTube"]').click()
# time.sleep(1)
#
# ## initializing window_handling
# handles2 = driver.window_handles
# print(handles2)    ## [parent, child1, child2]
#
# ## switch the driver to child2
# driver.switch_to.window(handles2[2])
# time.sleep(1)
#
# ## performing the operations in child2 window
# driver.find_element('xpath', '//input[@name="search_query"]').send_keys('python selenium')

########################################################################################################################

## Eg2

# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
# opts.add_argument("--disable-notifications")
#
# driver = webdriver.Chrome(opts)
# ac_obj = ActionChains(driver)
#
# driver.get('https://www.myntra.com/')
# time.sleep(2)
#
# home = driver.find_element('xpath', '//a[text() = "Home"][1]')
# ac_obj.move_to_element(home).perform()
# time.sleep(1)
#
# driver.find_element('xpath', '//a[text()= "Cups and Mugs"]').click()
# time.sleep(1)
#
# driver.find_element('xpath', '//h4[@class="product-product"][1]').click()
# time.sleep(1)
#
# ## initialize driver object
# handles = driver.window_handles
# print(handles)         ## [parent, child]
#
# ## switch the driver to the second child
# driver.switch_to.window(handles[1])
# time.sleep(1)
#
# # adding the product to the bag
# driver.find_element('xpath', '//div[text()="ADD TO BAG"]').click()
# time.sleep(1)
#
# ## switch back to the parent window
# driver.switch_to.window(handles[0])
# time.sleep(1)
#
# ##
# driver.find_element('xpath', '//h4[@class="product-product"][2]').click()
# time.sleep(1)
#
# ##
# handles2 = driver.window_handles
# print(handles2)  ## [parent, child1, child2]
#
# ## switch the driver to the second child
# driver.switch_to.window(handles2[2])
#
# ## adding the product to the bag
# driver.find_element('xpath', '//div[text()="ADD TO BAG"]').click()
# time.sleep(1)





















