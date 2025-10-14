'''
Dependency : We can create the dependencies between the testcases.
             One testcase can be dependent on other testcases.

             SYNTAX: @pytest.mark.dependency()           ## Independent testcase
                     def test_func1():
                          pass

                      @pytest.mark.dependency(depends=['test_func1'])           ##  Dependent testcase
                      def test_func2():
                            pass

                        test_func2 is dependent on test_func1

                        If the independent testcase executes without any error, then dependent also executes without any error
                        If independent testcase itself is not working fine, then the dependent testcase will be skipped
'''

import time
import pytest

# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
#
# @pytest.fixture(scope='module')
# def setup():
#     driver = webdriver.Chrome(opts)
#     driver.get('https://www.saucedemo.com/')
#     time.sleep(2)
#     yield driver
#
# ## setup --> driver
#
# @pytest.mark.dependency()                  ## Independent testcase
# def test_login():
#     driver = setup
#     wait_obj = WebDriverWait(driver, 5)
#     driver.find_element('xpath', '//input[@id="user-name"]').send_keys('standard_user')
#     time.sleep(1)
#     driver.find_element('xpath', '//input[@id="password"]').send_keys('secret_sauceeeee')
#     time.sleep(1)
#     driver.find_element('xpath', '//input[@id="login-button"]').click()
#     time.sleep(3)
#     wait_obj.until(expected_conditions.url_contains('inventory'))
#
# @pytest.mark.dependency(depends=['test_login'])     ## Dependent testcase
# def test_logout():
#     driver = setup
#     driver.find_element('xpath', '//button[@id="react-burger-menu-btn"]').click()
#     time.sleep(2)
#     driver.find_element('xpath', '//a[text()="Logout"]').click()

########################################################################################################################

# @pytest.mark.dependency()          ## Ind
# def test_login():
#     print("login executing")
#
# @pytest.mark.dependency(depends=['test_login'])      ## Dep
# def test_logout():
#     print("logout executing")

## collected 2 items
## test_depends.py::test_login         login executing         PASSED
## test_depends.py::test_logout        logout executing        PASSED

'''
If independent testcase is working fine, then dependent testcase also executes fine
'''

########################################################################################################################

# @pytest.mark.dependency()          ## Ind
# def test_login():
#     raise Exception
#
# @pytest.mark.dependency(depends=['test_login'])      ## Dep
# def test_logout():
#     print("logout executing")
#
## collected 2 items
## test_depends.py::test_login         FAILED
## test_depends.py::test_logout        SKIPPED (test_logout depends on test_login)

########################################################################################################################

# @pytest.mark.dependency()          ## Ind
# def test_login():
#     print("login executing")
#
# @pytest.mark.dependency()
# def test_signup():
#     print("signup executing")
#
# @pytest.mark.dependency(depends=['test_login', 'test_signup'])      ## Dep
# def test_logout():
#     print("logout executing")

## collected 3 items
## test_depends.py::test_login         login executing         PASSED
## test_depends.py::test_signup        signup executing        PASSED
## test_depends.py::test_logout        logout executing        PASSED

########################################################################################################################

# @pytest.mark.dependency()          ## Ind
# def test_login():
#     print("login executing")
#
# @pytest.mark.dependency()
# def test_signup():
#     raise Exception
#
# @pytest.mark.dependency(depends=['test_login', 'test_signup'])      ## Dep
# def test_logout():
#     print("logout executing")

## collected 3 items
## test_depends.py::test_login         login executing     PASSED
## test_depends.py::test_signup                            FAILED
## test_depends.py::test_logout                            SKIPPED (test_logout depends on test_signup)

'''
Incase of multiple independent, if all the independent testcase executes without error then, dependent also works fine.
If any one of the independent testcase fails, then the dependent testcase gets skipped 
'''

########################################################################################################################

# @pytest.mark.dependency()          ## Ind
# def test_login():
#     print("login executing")
#
# @pytest.mark.dependency(depends=['test_login'])
# def test_signup():
#     print("signup executing")
#
# @pytest.mark.dependency(depends=['test_login'])      ## Dep
# def test_logout():
#     print("logout executing")

## collected 3 items
## test_depends.py::test_login         login executing        PASSED
## test_depends.py::test_signup        signup executing       PASSED
## test_depends.py::test_logout        logout executing       PASSED

########################################################################################################################

# @pytest.mark.dependency()          ## Ind
# def test_login():
#     pr("login executing")
#
# @pytest.mark.dependency(depends=['test_login'])
# def test_signup():
#     print("signup executing")
#
# @pytest.mark.dependency(depends=['test_login'])      ## Dep
# def test_logout():
#     print("logout executing")

# collected 3 items
# test_depends.py::test_login         FAILED
# test_depends.py::test_signup        SKIPPED (test_signup depends on test_login)
# test_depends.py::test_logout        SKIPPED (test_logout depends on test_login)

########################################################################################################################

# class TestSample:
#
#     @pytest.mark.dependency()          ## Ind
#     def test_login(self):
#         print("login executing")
#
#     @pytest.mark.dependency(depends=['test_login'])      ## Dep
#     def test_logout(self):
#         print("logout executing")

## collected 2 items
## test_depends.py::TestSample::test_login         login executing         PASSED
## test_depends.py::TestSample::test_logout                                SKIPPED (test_logout depends on test_login)

'''
In the above example, pytest will look for test_login in the global area.
There is no independent testcase in the global area. 
'''

########################################################################################################################

# class TestSample:
#
#     @pytest.mark.dependency()          ## Ind
#     def test_login(self):
#         print("login executing")
#
#     @pytest.mark.dependency(depends=['TestSample::test_login'])      ## Dep
#     def test_logout(self):
#         print("logout executing")

## collected 2 items
## test_depends.py::TestSample::test_login     login executing     PASSED
## test_depends.py::TestSample::test_logout    logout executing    PASSED

########################################################################################################################

class TestSample:

    @pytest.mark.dependency()          ## Ind
    def test_login(self):
        pr("login executing")

    @pytest.mark.dependency(depends=['TestSample::test_login'])      ## Dep
    def test_logout(self):
        print("logout executing")

## collected 2 items
## test_depends.py::TestSample::test_login FAILED
## test_depends.py::TestSample::test_logout SKIPPED (test_logout depends on TestSample::test_login)
