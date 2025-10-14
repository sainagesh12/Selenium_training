'''
To group the testcases, we go for markers.

There are 2 types of markers
*   in-built marker     :   There are 4 types of inbuilt markers
                            *   skip
                            *   skipif
                            *   parametrize
                            *   xfail

*   custom marker

'''

import pytest
import time

# def test_login():
#     print("login executing")
#
# @pytest.mark.sanity
# def test_reg():
#     print("reg executing")
#
# @pytest.mark.sanity
# def test_signup():
#     print("signup executing")
#
# def test_logout():
#     print("logout executing")
#
# ## In terminal -->  pytest test_markers.py -vs -m="sanity"
# ## collected 4 items / 2 deselected / 2 selected
# ## test_markers.py::test_reg       reg executing           PASSED
# ## test_markers.py::test_signup    signup executing        PASSED

################################################################################

# @pytest.mark.sanity
# def test_login():
#     print("login executing")
#
# @pytest.mark.smoke
# def test_reg():
#     print("reg executing")
#
# @pytest.mark.regression
# def test_signup():
#     print("signup executing")
#
# @pytest.mark.sanity
# def test_logout():
#     print("logout executing")
#
# ## In terminal
# ## pytest test_markers.py -vs -m="sanity"                   --> test_login and test_logout will execute
# ## pytest test_markers.py -vs -m="smoke"                    --> test_reg will execute
# ## pytest test_markers.py -vs -m="regresion"                --> test_signup will execute
# ## pytest test_markers.py -vs -m="sanity and smoke"         --> collected 4 items / 4 deselected / 0 selected
# ## pytest test_markers.py -vs -m="sanity and regression"    --> collected 4 items / 4 deselected / 0 selected
# ## pytest test_markers.py -vs -m="smoke and regression"     --> collected 4 items / 4 deselected / 0 selected
# ## pytest test_markers.py -vs -m="sanity or regression"     --> test_login, test_signup and test_logout will execute
# ## pytest test_markers.py -vs -m="sanity or smoke"          --> test_login, test_reg and test_logout will execute
# ## pytest test_markers.py -vs -m="smoke or regression"      --> test_reg and test_signup will execute
# ## pytest test_markers.py -vs -m="not smoke"                --> test_login, test_signup and test_logout will execute
# ## pytest test_markers.py -vs -m="not sanity"               --> test_reg and test_signup will execute
# ## pytest test_markers.py -vs -m="not regression"           --> test_login, test_reg and test_logout will execute

################################################################################

# @pytest.mark.sanity
# @pytest.mark.smoke
# def test_login():
#     print("login executing")
#
# @pytest.mark.regression
# @pytest.mark.sanity
# def test_reg():
#     print("reg executing")
#
# @pytest.mark.regression
# def test_signup():
#     print("signup executing")
#
# @pytest.mark.sanity
# @pytest.mark.smoke
# def test_logout():
#     print("logout executing")
#
# ## In terminal
# ## pytest test_markers.py -vs -m="sanity"                   --> test_login, test_reg, test_logout will execute
# ## pytest test_markers.py -vs -m="smoke"                    --> test_login and test_logout will execute
# ## pytest test_markers.py -vs -m="regression"               --> test_reg and test_signup will execute
# ## pytest test_markers.py -vs -m="sanity and smoke"         --> test_login and test_logout will execute
# ## pytest test_markers.py -vs -m="sanity and regression"    --> test_reg will execute
# ## pytest test_markers.py -vs -m="smoke and regression"     --> 0
# ## pytest test_markers.py -vs -m="sanity or smoke"          --> test_login, test_reg, test_logout will execute
# ## pytest test_markers.py -vs -m="sanity or regression"     --> All 4 will execute
# ## pytest test_markers.py -vs -m="regression or smoke"      --> All 4 will execute
# ## pytest test_markers.py -vs -m="not smoke"                --> test_reg and test_signup will execute
# ## pytest test_markers.py -vs -m="not sanity"               --> test_signup will execute
# ## pytest test_markers.py -vs -m="not regression"           --> test_login and test_logout will execute
#
# #############################################################################################################
#
# @pytest.mark.sanity
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_reg(self):
#         print("reg executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")
#
# ## pytest test_markers.py -vs -m="sanity"   --> All 4 will execute
#
# ##############################################################################################################
#
# @pytest.mark.regression
# class TestSample:
#
#     @pytest.mark.sanity
#     def test_login(self):
#         print("login executing")
#
#     def test_reg(self):
#         print("reg executing")
#
#     @pytest.mark.smoke
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")

#############################################################################################################

'''
skip    :   To skip the execution of the testcases we use skip marker.
            It is an unconditional skip.  To skip the testcases we dont have to pass any condition or reason.
            If we want, we can pass the reason but it is not mandatory.
            It will just skip the execution of the testcases which are decorated with @pytest.mark.skip
            
            SYNTAX  :   @pytest.mark.skip
                        def test_func():
                            pass

'''
#
# def test_login():
#     print("login executing")
#
# @pytest.mark.skip
# def test_reg():
#     print("reg executing")
#
# @pytest.mark.skip
# def test_signup():
#     print("signup executing")
#
# def test_logout():
#     print("logout executing")
#
# ## collected 4 items
# ## test_markers.py::test_login         login executing         PASSED
# ## test_markers.py::test_reg                                   SKIPPED (unconditional skip)
# ## test_markers.py::test_signup                                SKIPPED (unconditional skip)
# ## test_markers.py::test_logout        logout executing        PASSED

########################################################################################################

# @pytest.mark.skip(reason="reg already done")
# def test_reg():
#     print("reg executing")
#
# @pytest.mark.skip(reason="signup already done")
# def test_signup():
#     print("signup executing")
#
# ## collected 2 items
# ## test_markers.py::test_reg           SKIPPED (reg already done)
# ## test_markers.py::test_signup        SKIPPED (signup already done)

########################################################################################################

# @pytest.mark.skip
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_reg(self):
#         print("reg executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")
#
#
# ## collected 4 items
# ## test_markers.py::TestSample::test_login SKIPPED (unconditional skip)
# ## test_markers.py::TestSample::test_reg SKIPPED (unconditional skip)
# ## test_markers.py::TestSample::test_signup SKIPPED (unconditional skip)
# ## test_markers.py::TestSample::test_logout SKIPPED (unconditional skip)


'''
NOTE    :   When we decorate the entire class with @pytest.mark.skip, it will skip the execution of the entire class.
            Execution of all the attributes will be skipped
'''
########################################################################################################

'''
skipif  :   skipif is also used to skip the execution of the testcases, but the skip is based on a condition
            skipif takes condition and reason as parametere.
            Both are mandatory parameters
            
            SYNTAX  :   @pytest.mark.skipif(condition, reason)
                        def test_func():
                            pass
                        
                        If the condition is True, it will skip the execution of the testcase
                        If the condition is False, then it will execute the testcase
'''


# @pytest.mark.skipif('p' in 'python', reason='condition is True')
# def test_login():
#     print("login executing")
#
# ## collected 1 item
# ## test_markers.py::test_login         SKIPPED (condition is True)

####################################################################################################

# @pytest.mark.skipif('p' in 'Python', reason='condition is True')
# def test_login():
#     print("login executing")
#
# ## collected 1 item
# ## test_markers.py::test_login         login executing         PASSED

####################################################################################################

# @pytest.mark.skipif('p' in 'Python')
# def test_login():
#     print("login executing")
#
# ## collected 1 item
# ## test_markers.py::test_login         ERROR
#
# ## Error because we have not given the reason

####################################################################################################

# @pytest.mark.skipif(True, reason='unnecessary testcase')
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_reg(self):
#         print("reg executing")
#
# ## collected 2 items
# ## test_markers.py::TestSample::test_login     SKIPPED (unnecessary testcase)
# ## test_markers.py::TestSample::test_reg       SKIPPED (unnecessary testcase)


####################################################################################################

# @pytest.mark.skipif(False, reason='unnecessary testcase')
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_reg(self):
#         print("reg executing")
#
# ## collected 2 items
# ## test_markers.py::TestSample::test_login     login executing         PASSED
# ## test_markers.py::TestSample::test_reg       reg executing           PASSED

####################################################################################################

'''
xfail   :   xfail stands for expected failure.
            It is used when a test is known to fail (bug not fixed yet, feature not implemented, etc.).
            Pytest will not count it as a failure in the test report.
            
            SYNTAX  :   @pytest.mark.xfail
                        def test_func():
                            pass
            
                        OUTPUT
                            XFAIL -->   expected failure
                            XPASS -->   test passed unexpectedly
'''

# @pytest.mark.xfail
# def test_case1():
#     print("case1 executing")
#
# ## collected 1 item
# ## test_markers.py::test_case1         case1 executing         XPASS
#
# ####################################################################################################
#
# @pytest.mark.xfail
# def test_case1():
#     raise Exception
#
# ## collected 1 item
# ## test_markers.py::test_case1             XFAIL

####################################################################################################
#
# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# wait_obj = WebDriverWait(driver, 5)
#
# driver.get('https://www.saucedemo.com/')
# time.sleep(2)
#
#
# @pytest.mark.xfail
# def test_login():
#     driver.find_element('id', 'user-name').send_keys('standard_user')
#     time.sleep(1)
#     driver.find_element('id', 'password').send_keys('secret_sauce')
#     time.sleep(1)
#     driver.find_element('id', 'login-button').click()
#     time.sleep(2)
#
#     wait_obj.until(expected_conditions.visibility_of_element_located(('xpath', '//span[text()="Products"]')))

####################################################################################################

'''
parametrize :   
'''

@pytest.mark.parametrize("a, b", [(10, 20)])
def test_add(a, b):
    print(a + b)

## collected 1 item
## test_markers.py::test_add[10-20]     30         PASSED

####################################################################################################

@pytest.mark.parametrize("a, b", [(10, 20), (-1, -2), (2, 3), (30, 50), (1, -1)])
def test_add(a, b):
    print(a + b)

## collected 5 items
## test_markers.py::test_add[10-20]    30          PASSED
## test_markers.py::test_add[-1--2]    -3          PASSED
## test_markers.py::test_add[2-3]      5           PASSED
## test_markers.py::test_add[30-50]    80          PASSED
## test_markers.py::test_add[1--1]     0           PASSED

####################################################################################################

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
wait_obj = WebDriverWait(driver, 5)

@pytest.mark.parametrize('username, password', [('standard_user', 'secret_sauce'), ('abcd', '12345667899'), ('standard', 'secret')])
def test_login(username, password):
    driver.get('https://www.saucedemo.com/')
    time.sleep(2)
    driver.find_element('xpath', '//input[@id="user-name"]').send_keys(username)
    time.sleep(1)
    driver.find_element('xpath', '//input[@id="password"]').send_keys(password)
    time.sleep(1)
    driver.find_element('xpath', '//input[@id="login-button"]').click()
    time.sleep(3)

    try:
        wait_obj.until(expected_conditions.url_contains('inventory'))
        print("Valid credentials, Successfull login")
    except:
        print("Invalid credentials, Unsucessfull login")

























