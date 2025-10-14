# def outer(func):
#     def wrapper(*args, **kwargs):
#         print("Good Morning")
#         func(*args, **kwargs)
#     return wrapper
#
# @outer
# def login():
#     print("login")
#
# login()

########################################################################################################################
'''
Fixture: @pytest.fixture() is a inbuilt decorator
It is a function which is used to perform setup and teardown operations
setup: The set of operations which executes before the execution of the test_function
teardown: The set of operations which executes after the execution of the test_function

SYNTAX : @pytest.fixture()
def func():
pass       ##setup
yield
pass       ##teardown

def test_func(func):
pass

We should pass the name of the fixture as a parameter for the test_functions. Pytest will automatically execute it

*autouse: autouse is a argument of fixture. It is an optional parameter.
When we give autouse=True, by default the fixture will be applied for all the test_functions/test_methods present in that module

*scope: It is an argument of a fixture. It is also an optional parameter.
scope defines the scope of a fixture.

When we give scope="class", the fixture will be applied on a class level.
Before the execution of the entire class, setup operation will be performed
After the execution of the entire class, teardown operation will be performed

When we give scope="module", the fixture will be applied on a module(file) level.
Before the execution of the entire module, setup operation will be performed
After the execution of the entire module, teardown operation will be performed

Be default, scope="function"

'''

import pytest

# @pytest.fixture()
# def greet():
#     print("Good morning")
#
# def test_login(greet):
#     print("login executing")
#
# def test_logout(greet):
#     print("logout executing")
#
# # collected 2 items
# # test_fixtures.py::test_login    Good morning    login executing         PASSED
# # test_fixtures.py::test_logout   Good morning    logout executing        PASSED

########################################################################################################################

# @pytest.fixture()
# def greet():
#     print("Good morning")
#
# def test_login(greet):
#     print("login executing")
#
# def test_signup():
#     print("signup executing")
#
# def test_logout(greet):
#     print("logout executing")

# collected 3 items
# test_fixtures.py::test_login    Good morning       login executing          PASSED
# test_fixtures.py::test_signup                      signup executing         PASSED
# test_fixtures.py::test_logout   Good morning       logout executing         PASSED

########################################################################################################################

# @pytest.fixture()
# def greet():
#     print("Good morning")
#
# def test_login(greet):
#     print("login executing")
#
# def test_signup():
#     print("signup executing")
#
# def test_logout(greet):
#     print("logout executing")

########################################################################################################################

# @pytest.fixture()
# def greet():
#     print("Good morning")  ## setup
#     yield
#     print("Good evening")  ## teardown
#
# def test_login(greet):
#     print("login executing")
#
# def test_signup(greet):
#     print("signup executing")
#
# def test_logout(greet):
#     print("logout executing")

# collected 3 items
# test_fixtures.py::test_login    Good morning      login executing     PASSED       Good evening
# test_fixtures.py::test_signup   Good morning      signup executing    PASSED       Good evening
# test_fixtures.py::test_logout   Good morning      logout executing    PASSED       Good evening

'''
NOTE: The operations before yield will execute before the execution of the test function 
The operations after yield will execute after the execution of the test execution
'''

########################################################################################################################

# @pytest.fixture(autouse=True)
# def greet():
#     print("Good morning")  ## setup
#     yield
#     print("Good evening")  ## teardown
#
# def test_login(greet):
#     print("login executing")
#
# def test_signup(greet):
#     print("signup executing")
#
# def test_logout(greet):
#     print("logout executing")

# collected 3 items
# test_fixtures.py::test_login        Good morning        login executing     PASSED      Good evening
# test_fixtures.py::test_signup       Good morning        signup executing    PASSED      Good evening
# test_fixtures.py::test_logout       Good morning        logout executing    PASSED      Good evening

'''
NOTE: When we use autouse=True, the fixture will be applied for all the test_functions in that module by default.
'''

########################################################################################################################

# @pytest.fixture()
# def greet():
#     print("Good morning")  ## setup
#     yield
#     print("Good evening")  ## teardown
#
# class TestSample:
#
#     def test_login(self, greet):
#         print("login executing")
#
#     def test_signup(self, greet):
#         print("signup executing")
#
#     def test_logout(self, greet):
#         print("logout executing")

# collected 3 items
# test_fixtures.py::TestSample::test_login    Good morning    login executing     PASSED      Good evening
# test_fixtures.py::TestSample::test_signup   Good morning    signup executing    PASSED      Good evening
# test_fixtures.py::TestSample::test_logout   Good morning    logout executing    PASSED      Good evening

########################################################################################################################

# @pytest.fixture(autouse=True)
# def greet():
#     print("Good morning")  ## setup
#     yield
#     print("Good evening")  ## teardown
#
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")

# collected 3 items
# test_fixtures.py::TestSample::test_login    Good morning    login executing     PASSED      Good evening
# test_fixtures.py::TestSample::test_signup   Good morning    signup executing    PASSED      Good evening
# test_fixtures.py::TestSample::test_logout   Good morning    logout executing    PASSED      Good evening

########################################################################################################################

# @pytest.fixture(scope='class')
# def greet():
#     print("Good morning")  ## setup
#     yield
#     print("Good evening")  ## teardown
#
# class TestSample:
#
#     def test_login(self, greet):
#         print("login executing")
#
#     def test_signup(self, greet):
#         print("signup executing")
#
#     def test_reg(self, greet):
#         print("reg executing")
#
#     def test_logout(self, greet):
#         print("logout executing")
#
# # collected 4 items
# # test_fixtures.py::TestSample::test_login    Good morning    login executing     PASSED
# # test_fixtures.py::TestSample::test_signup                   signup executing    PASSED
# # test_fixtures.py::TestSample::test_reg                      reg executing       PASSED
# # test_fixtures.py::TestSample::test_logout                   logout executing    PASSED      Good evening

########################################################################################################################

# @pytest.fixture(scope='class', autouse=True)
# def greet():
#     print("Good morning")  ## setup
#     yield
#     print("Good evening")  ## teardown
#
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_reg(self):
#         print("reg executing")
#
# class TestExample:
#
#     def test_wishlist(self):
#         print("wishlist executing")
#
#     def test_cart(self):
#         print("cart executing")
#
#     def test_logout(self):
#         print("logout executing")

# collected 6 items
# test_fixtures.py::TestSample::test_login    Good morning    login executing     PASSED
# test_fixtures.py::TestSample::test_signup                   signup executing    PASSED
# test_fixtures.py::TestSample::test_reg                      reg executing       PASSED      Good evening
# test_fixtures.py::TestExample::test_wishlist Good morning   wishlist executing  PASSED
# test_fixtures.py::TestExample::test_cart                    cart executing      PASSED
# test_fixtures.py::TestExample::test_logout                  logout executing    PASSED      Good evening

########################################################################################################################

# @pytest.fixture(scope='module', autouse=True)
# def greet():
#     print("Good morning")  ## setup
#     yield
#     print("Good evening")  ## teardown
#
# def test_signup():
#     print("signup executing")
#
# def test_cart():
#     print("cart executing")
#
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_reg(self):
#         print("reg executing")
#
# class TestExample:
#
#     def test_wishlist(self):
#         print("wishlist executing")
#
#     def test_logout(self):
#         print("logout executing")
#
# collected 6 items
# test_fixtures.py::test_signup   Good morning    signup executing    PASSED
# test_fixtures.py::test_cart                     cart executing      PASSED
# test_fixtures.py::TestSample::test_login        login executing     PASSED
# test_fixtures.py::TestSample::test_reg          reg executing       PASSED
# test_fixtures.py::TestExample::test_wishlist    wishlist executing  PASSED
# test_fixtures.py::TestExample::test_logout      logout executing    PASSED  Good evening

########################################################################################################################

import time

# def test_login():
#     print("login executing")
#
# def test_logout():
#     print("logout executing")
#
# ## collected 2 items
# ## test_basics.py::test_login      login executing         PASSED
# ## test_basics.py::test_logout     logout executing        PASSED

####################################################################################################

# def test_login():
#     print("login executing")
#
# def signup():
#     print("signup executing")
#
# def test_logout():
#     print("logout executing")
#
# ## collected 2 items
# ## test_basics.py::test_login      login executing         PASSED
# ## test_basics.py::test_logout     logout executing        PASSED
#
# ## signup is not following the pytest rules. It is not a test_function.
# ## Pytest cannot recognize the functions which are not following the rules

####################################################################################################

# def test_login():
#     print("login executing")
#     def test_signup():
#         print("signup executing")
#
#
# ## collected 1 item
# ## test_basics.py::test_login      login executing     PASSED
#
# ## Incase of nested test_functions pytest can only execute outer test_function
# ## Pytest cannot recognize the inner test_function

####################################################################################################
#
# def test_login():
#     raise Exception
#
# def test_signup():
#     print("signup executing")
#
# def test_logout():
#     print("logout executing")
#
# ## collected 3 items
# ## test_basics.py::test_login                              FAILED
# ## test_basics.py::test_signup     signup executing        PASSED
# ## test_basics.py::test_logout     logout executing        PASSED
#
# ## NOTE :   Error in one testcase doesnot affect the execution of the other testcases

####################################################################################################

# def test_login():
#     print("login executing")
#
# def test_signup():
#     print("signup executing")
#
# def test_logout():
#     print("logout executing")
#
# test_login()
# test_signup()
# test_logout()
#
# ## collecting ... login executing
# ## signup executing
# ## logout executing
# ## collected 3 items
# ## test_basics.py::test_login      login executing     PASSED
# ## test_basics.py::test_signup     signup executing    PASSED
# ## test_basics.py::test_logout     logout executing    PASSED
#
# ## NOTE :   When we call the test functions, execution will happen twice

####################################################################################################

# def test_add(a, b):
#     print(a + b)
#
# ## collected 1 item
# ## test_basics.py::test_add        ERROR
#
# ## NOTE :   test_functions donot take any parameters

####################################################################################################

# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_logout(self):
#         print("logout executing")
#
# ## collected 2 items
# ## test_basics.py::TestSample::test_login      login executing     PASSED
# ## test_basics.py::TestSample::test_logout     logout executing    PASSED


####################################################################################################

# class TestSample:
#
#     def login(self):
#         print("login executing")
#
#     def logout(self):
#         print("logout executing")
#
# ## collected 0 items
#
# ## attributes are not following the pytest rules

####################################################################################################

# class Sample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_logout(self):
#         print("logout executing")
#
# ## collected 0 items

####################################################################################################

# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_logout(self):
#         print("logout executing")
#
# s_obj = TestSample()
# s_obj.test_login()
# s_obj.test_logout()
#
# ## collecting ... login executing
# ## logout executing
# ## collected 2 items
# ## test_basics.py::TestSample::test_login      login executing         PASSED
# ## test_basics.py::TestSample::test_logout     logout executing        PASSED
#
# ## When we create the object for the TestClass and call the attributes, execution will happen twice

####################################################################################################

# class TestSample:
#
#     def test_login(self, argument):
#         print("login executing")
#
# ## collected 1 item
# ## test_basics.py::TestSample::test_login ERROR
#
# ## test_attributes donot take any parameters

####################################################################################################

# class TestSample:
#
#     def __init__(self):
#         pass
#
#     def test_login(self):
#         print("login executing")
#
#     def test_logout(self):
#         print("logout executing")
#
# ## collected 0 items
# ## PytestCollectionWarning: cannot collect test class 'TestSample' because it has a __init__ constructor

####################################################################################################

import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

@pytest.fixture(scope='class')
def launching_browser():
    driver = webdriver.Chrome(opts)
    driver.implicitly_wait(10)
    driver.get('https://demowebshop.tricentis.com/')
    time.sleep(2)
    yield driver
    driver.close()

##launching_browser --> driver = webdriver.chrome()

class TestRegister:

    def test_reg_link(self, launching_browser):  ## launching_browser --> driver
        launching_browser.find_element('xpath', '//a[text()="Register"]').click()

    def test_gender_btn(self, launching_browser):
        launching_browser.find_element('id', 'gender-male').click()

    def test_fname(self, launching_browser):
        launching_browser.find_element('id', 'FirstName').send_keys('Ram')

    def test_lname(self, launching_browser):
        launching_browser.find_element('id', 'LastName').send_keys('Sharma')

    def test_reg_email(self, launching_browser):
        launching_browser.find_element('id', 'Email').send_keys('ram@gmail.com')

    def test_reg_pwd(self, launching_browser):
        launching_browser.find_element('id', 'Password').send_keys('ram@12345')

    def test_confirm_pwd(self, launching_browser):
        launching_browser.find_element('id', 'ConfirmPassword').send_keys('ram@12345')
        time.sleep(2)

class TestLogin:

    def test_login_link(self, launching_browser):
        launching_browser.find_element('xpath', '//a[text()="Log in"]').click()
        time.sleep(2)

    def test_login_email(self, launching_browser):
        launching_browser.find_element('id', 'Email').send_keys('ram@gmail.com')

    def test_login_pwd(self, launching_browser):
       launching_browser.find_element('id', 'Password').send_keys('ram@12345')






