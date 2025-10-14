# def login():
#     print("login executing")
#
# def logout():
#     print("logout executing")
#
# login()
# logout()
#
# ## To execute a function, we should give the function call

########################################################################################################

# class Sample:
#
#     def login(self):
#         print("login executing")
#
#     def logout(self):
#         print("logout executing")
#
# s_obj = Sample()
# s_obj.login()
# s_obj.logout()
#
# ## To execute the class, we should create the object and call the attributes

########################################################################################################

'''
Pytest  :   Pytest is a unit testing framework.
            Testing the small portion of the entire program is Unit-testing

            To install pytest
            Go to command prompt    --> pip install pytest

            RULES
            *   filename should always start with test_ or end with _test
                Eg  :   test_filename.py        OR      filename_test.py
            *   function names should start with test_
                Eg  :   def test_funcname():
                            pass
            *   class names also should start with Test
                Eg  :   class TestClassName:
                            pass

            When we follow the rules, pytest will automatically recognize the files, functions and classes which are following
            the pytest rules.
            So, we can execute them without calling the test_functions or creating the object for the TestClass

            To execute the test files
            Right click anywhere on the test_file --> open in --> terminal --> pytest test_filename.py -vs
                -v  :   Verbosity.  This gives the detailed explanation of the code
                -s  :   Scripting.  This will print all the print statements

'''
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

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

driver.get('https://demowebshop.tricentis.com/')
time.sleep(2)

class TestRegister:

    def test_reg_link(self):
        driver.find_element('xpath', '//a[text()="Register"]').click()
        time.sleep(2)

    def test_gender_btn(self):
        driver.find_element('id', 'gender-male').click()

    def test_fname(self):
        driver.find_element('id', 'FirstName').send_keys('Ram')

    def test_lname(self):
        driver.find_element('id', 'LastName').send_keys('Sharma')

    def test_reg_email(self):
        driver.find_element('id', 'Email').send_keys('ram@gmail.com')

    def test_reg_pwd(self):
        driver.find_element('id', 'Password').send_keys('ram@12345')

    def test_confirm_pwd(self):
        driver.find_element('id', 'ConfirmPassword').send_keys('ram@12345')
        time.sleep(2)

class TestLogin:

    def test_login_link(self):
        driver.find_element('xpath', '//a[text()="Log in"]').click()
        time.sleep(2)

    def test_login_email(self):
        driver.find_element('id', 'Email').send_keys('ram@gmail.com')

    def test_login_pwd(self):
        driver.find_element('id', 'Password').send_keys('ram@12345')

















