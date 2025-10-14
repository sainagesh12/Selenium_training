'''
Launch the application


'''
import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

## launch the application
driver.get('https://www.myntra.com/')
time.sleep(2)

## maximize window
driver.maximize_window()
time.sleep(2)

# ## minimize window
# driver.minimize_window()

## To go back
driver.back()
time.sleep(2)

## To go forward
driver.forward()
time.sleep(2)

## To refresh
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
driver.save_screenshot('myntra_ss.png')
driver.save_screenshot(r'C:\Users\Ramya\PycharmProjects\Sel-M15-Aug11\files_\myn_ss.png')

## close the browser
driver.close()

























