'''
xpath : to locate any web-element on the application uniquely, we go for xpath.
We can locate the elements using attributes, can locate elements using text,
indexing is possible, can locate dynamically changing elements, backtraversing is possible.
We can locate any web-element on the web-application using xpath

There are two types of xpath
* absolute xpath : starts from the root of the html
We use / to write the absolute xpath
/ represents immediate child
* relative xpath : does not start from the xpath
We use // to write the relative xpath
// represents any child
'''
from selenium.webdriver.support.expected_conditions import element_to_be_selected

# ##Eg1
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
# driver.get('C:\Users\Sai Nagesh\PycharmProjects\PythonProject\selenium_training\files\css_selector_dup.html')
# time.sleep(2)
#
# driver.find_element('xpath', 'html/body/input[1]').send_keys('Nagesh')
# time.sleep(1)
# driver.find_element('xpath', 'html/body/input[2]').send_keys('Nagesh@12345')
# time.sleep(1)

###########################################################################################################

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
# driver.get('https://www.saucedemo.com/')
# time.sleep(2)
#
# driver.find_element('xpath', 'html/body/div/div/div[2]/div[1]/div/div/form/div[1]/input').send_keys('standard_user')
# time.sleep(1)
# driver.find_element('xpath', 'html/body/div/div/div[2]/div[1]/div/div/form/div[2]/input').send_keys('secret_sauce')
# time.sleep(1)
# driver.find_element('xpath', 'html/body/div/div/div[2]/div[1]/div/div/form/input').click()
# time.sleep(1)

#########################################################################################################

'''
attributes : //tagname[@attr_name="attr_value"]
'''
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
# driver.get('https://www.saucedemo.com/')
# time.sleep(2)
#
# driver.find_element('xpath', '//input[@id="user-name"]').send_keys('standard_user')
# time.sleep(1)
# driver.find_element('xpath', '//input[@id="password"]').send_keys('secret_sauce')
# time.sleep(1)
# driver.find_element('xpath', '//input[@id="login-button"]').click()
# time.sleep(3)
# driver.find_element('xpath', '//button[@id="react-burger-menu-btn"]').click()
# time.sleep(2)
# driver.find_element('xpath', '//a[@id="logout_sidebar_link"]').click()
# time.sleep(1)

###################################################################################################
# import time
# ## Eg1
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(2)
#
# driver.find_element('xpath', '//input[@name="firstname"]').send_keys('Harry')
# time.sleep(1)
# driver.find_element('xpath', '//input[@name="lastname"]').send_keys('Potter')
# time.sleep(1)
# driver.find_element('xpath', '//input[@name="reg_email__"]').send_keys('harry@gmail.com')
# time.sleep(1)
# driver.find_element('xpath', '//input[@name="reg_passwd__"]').send_keys('harry@12345')
# time.sleep(1)

#################################################################################################

'''
text(): //tagname[text()="text"]
'''
#
#
# import time
#
# ##Eg2
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.flipkart.com/')
# time.sleep(2)
# driver.find_element('xpath', '//span[text()="Mobiles & Tablets"]').click()
# time.sleep(1)
# driver.find_element('xpath', '//a[text()="Flights"]').click()
# time.sleep(1)
# driver.find_element('xpath', '//a[text()="Login"]').click()
# time.sleep(1)

#######################################################################################

# import time
#
# ##Eg3
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.swarovski.com/')
# time.sleep(2)
#
# driver.find_element('xpath', '//span[text()="Jewelry"]').click()
# time.sleep(1)
# driver.find_element('xpath', '//span[text()="Decorations"]').click()
# time.sleep(1)
# driver.find_element('xpath', '//span[text()="Swarovski Created Diamonds"]').click()
# time.sleep(1)

##################################################################################################
'''
Group indexing  :   (any_xpath)[index_num]
'''


# import time
#
# ##Eg3
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(2)
#
# driver.find_element('xpath', '(//input[@type="text"][1])').send_keys('Sherlock')
# time.sleep(1)
# driver.find_element('xpath', '(//input[@type="text"][2])').send_keys('Holmes')
# time.sleep(1)
# driver.find_element('xpath', '(//input[@id="sex"][2])').click()
# time.sleep(1)
# driver.find_element('xpath', '(//input[@type="text"][5])').send_keys('sherlock@gmail.com')
# time.sleep(1)
# driver.find_element('xpath', '(//input[@type="text"][6])').send_keys('sherlock@12345')
# time.sleep(1)

####################################################################################################
# import time
#
# ##Eg2
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.youtube.com/')
# time.sleep(2)
#
# driver.find_element('xpath', '//input[@name="search_query"]').send_keys('WAR2')
# time.sleep(1)
# driver.find_element('xpath', '//button[@title="Search"]').click()
# time.sleep(1)
# driver.find_element('xpath', '(//a[@id="video-title"])[1]').click()
# time.sleep(1)

##################################################################################################

# import time
#
# ##Eg3
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://store.steampowered.com/login/?redir=&redir_ssl=1')
# time.sleep(2)
# driver.find_element('xpath', '//a[text()="login"]').click()
# time.sleep(1)
# driver.find_element('xpath', '//input[@type="text"][1]').send_keys('nagesh_kolagani')
# time.sleep(1)
# driver.find_element('xpath', '//input[@type="password"]').send_keys('nagesh@12345')
# time.sleep(1)
# driver.find_element('xpath', '//button[text()="Sign in"]').click()
# time.sleep(1)

#############################################################################################################

# ##Eg4
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.primevideo.com/')

###############################################################################################################
# import time
# '''
# contains : Locate the partial text of any tagname.
# SYNTAX: //tagname[contains(text(),"partial_text")]
# '''
#
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.giva.co/')
# time.sleep(2)
#
# driver.find_element('xpath', '//span[contains (text(),"Gold with Lab Diamonds")]').click()
# time.sleep(1)
# driver.find_element('xpath', '//span[contains (text(),"Collections")]').click()
# time.sleep(1)
# driver.find_element('xpath', '//span[contains (text(),"GIVA Gift Card")]').click()
# time.sleep(1)

#####################################################################################################
# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.malabargoldanddiamonds.com/')
# time.sleep(2)
#
# driver.find_element('xpath', '//a[contains(text(),"Uncut Diamond")]').click()
# time.sleep(1)
# driver.find_element('xpath', '//a[contains(text(),"Silver")][1]').click()
# time.sleep(1)
# driver.find_element('xpath', '//a[contains(text(),"jewellery")]').click()
# time.sleep(1)

################################################################################################
'''
Dependent-Independent xpath
* Identify the Dependent and Independent xpath
* Write the xpath of the Independent element
* Traverse back until we get the common match for dependent-independent element
'''
# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get(r'C:\Users\Sai Nagesh\PycharmProjects\PythonProject\selenium_training\files\demo.html')
# time.sleep(2)
# driver.find_element('xpath','//td[text()="Ruby"]/..//input[@name="download"]').click()
# time.sleep(1)
# driver.find_element('xpath', '//td[text()="Windows"]/..//a[text()="Download"]').click()
# time.sleep(1)

############################################################################################################

# ##Eg3
#
# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.python.org/')
# time.sleep(2)
#
# ## clicking on downloads
# driver.find_element('xpath', '//a[text()="Downloads"][1]').click()
# time.sleep(1)
#
# driver.find_element('xpath', '//a[text()="Python 3.13.4"]/../..//a[text()="Release Notes"]').click()
# time.sleep(1)

#############################################################################################################

# ##Eg4
#
# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://www.iforex.in/tools/live-rates')
# time.sleep(2)
#
# gold_sellprice = driver.find_element('xpath', '//div[text()="Gold"]/../..//span'[2])
# print(gold_sellprice)        ##web-element
# print(f"Sell price of Gold is {gold_sellprice.text}")
#
# gold_buyprice = driver.find_element('xpath', '//div[text()="Gold"]/../..//span'[3])
# print(f"Buy price of Gold is {gold_buyprice.text}")

#######################################################################################################

##Eg5

# import time
# from selenium import webdriver
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get('https://in.tradingview.com/')
# time.sleep(2)
#
# driver.find_element('xpath', '//span[text()="Search"]').click()
# time.sleep(1)
#
# driver.find_element('xpath', '//input[@name="query"]').send_keys('Tatamotors')
# time.sleep(2)
#
# driver.find_element('xpath', '(//button[@aria-label="Search"])[3]').click()
# time.sleep(2)
#
# tatamotors = driver.find_element('xpath', '//span[text()="TATAMOTORS"]/../../..//span[@class="priceWrapper-qWcO4bp9"]')
# print(tatamotors.text)







