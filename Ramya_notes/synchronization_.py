import time

# ## time.sleep()
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\Ramya\PycharmProjects\Sel-M15-Aug11\files_\loading.html')
# time.sleep(20)
# driver.find_element('xpath', '//input[@name="fname"]').send_keys('Sawan')
# time.sleep(1)
# driver.find_element('xpath', '//input[@name="lname"]').send_keys('kumar')
#
###################################################################################################

# ## implicit_wait
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.implicitly_wait(30)
#
# driver.get(r'C:\Users\Ramya\PycharmProjects\Sel-M15-Aug11\files_\loading.html')
#
# driver.find_element('xpath', '//input[@name="fname"]').send_keys('Sawan')
# time.sleep(1)
# driver.find_element('xpath', '//input[@name="lname"]').send_keys('kumar')

###################################################################################################


# from selenium import webdriver
#
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\Ramya\PycharmProjects\Sel-M15-Aug11\files_\loading.html')
#
#
# driver.find_element('xpath', '//input[@name="fname"]').send_keys('Sawan')
# driver.find_element('xpath', '//input[@name="lname"]').send_keys('kumar')

###################################################################################################


from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

wait_obj = WebDriverWait(driver, 10)

driver.get('https://www.saucedemo.com/')
time.sleep(2)

driver.find_element('id', 'user-name').send_keys('standard_userrrrrrr')
time.sleep(1)
driver.find_element('id', 'password').send_keys('secret_sauce')
time.sleep(1)
driver.find_element('id', 'login-button').click()
time.sleep(2)

try:
    wait_obj.until(expected_conditions.visibility_of_element_located(('xpath', '//span[text()="Products"]')))
    print("succesfull login")
except:
    print("unsuccesfull login")


























































