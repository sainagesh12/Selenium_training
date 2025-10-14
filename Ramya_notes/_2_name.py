import time

# ## Eg1
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.instagram.com/')
# time.sleep(2)
#
# driver.find_element('name', 'username').send_keys('vijay_c')
# time.sleep(1)
# driver.find_element('name', 'password').send_keys('vijay@123456')

###############################################################################

## Eg2

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://www.facebook.com/r.php?entry_point=login')
time.sleep(2)

driver.find_element('name', 'firstname').send_keys('Thrithu')
time.sleep(1)
driver.find_element('name', 'lastname').send_keys('Kesavan')
time.sleep(1)
driver.find_element('name', 'reg_email__').send_keys('thrithu@gmail.com')
time.sleep(1)
driver.find_element('name', 'reg_passwd__').send_keys('thrithu@12345')








