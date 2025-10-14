"""
Launch the application


"""
import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

## launch the application
driver.get('https://www.amazon.in/')
time.sleep(2)

## maximize window
driver.maximize_window()
time.sleep(2)

## minimize window
driver.minimize_window()
time.sleep(2)

## to go back
driver.back()
time.sleep(2)

## to go forward
driver.forward()
time.sleep(2)

## to refresh
driver.refresh()
time.sleep(2)

## fullscreen window
driver.fullscreen_window()
time.sleep(2)

##
print(driver.current_url)
print(driver.title)
print(driver.name)

## Take screenshot
driver.save_screenshot('amazon_ss.png')
driver.save_screenshot(r':C:\Users\Sai Nagesh\PycharmProjects\PythonProject\selenium_training\files\amazon_ss.png')

## close the browser
driver.close()












class BankAccount:

    @property
    def check_balance(self):
        return "The total amount is Rs.1000000"

b = BankAccount()
print(b.check_balance)







