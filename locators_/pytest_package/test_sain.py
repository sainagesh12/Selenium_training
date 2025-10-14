from os import terminal_size

import pytest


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


class TestSample:

    @pytest.mark.sanity
    @pytest.mark.smoke
    def test_login(self):
        print("login executing")

    @pytest.mark.smoke
    @pytest.mark.regression
    def test_reg(self):
        print("reg executing")

    @pytest.mark.regression
    def test_signup(self):
        print("signup executing")

    @pytest.mark.sanity
    @pytest.mark.smoke
    def test_logout(self):
        print("logout executing")

# # In terminal
# # pytest test_sain.py -vs -m="sanity"  ---> login, reg, signup, logout, all executed
# # pytest test_sain.py -vs -m="smoke"   ---> login, reg, logout are executed
# # pytest test_sain.py -vs -m="regression" ---> reg, signup are executed
# ## pytest test_sain.py -vs -m="sanity and smoke" ---> login and logout are executed
# ## pytest test_sain.py -vs -m="sanity and regression" ---> 0 selected
# ## pytest test_sain.py -vs -m="smoke and regression" ---> reg is executed
# ## pytest test_sain.py -vs -m="sanity or smoke" ---> login, reg, logout are executed
# ## pytest test_sain.py -vs -m="sanity or regression" ---> login , reg, signup and logout are executed
# ## pytest test_sain.py -vs -m="regression or smoke" ---> login, reg, signup and logout are executed
# ## pytest test_sain.py -vs -m="not smoke" ---> signup is executed
# ## pytest test_sain.py -vs -m="not sanity" ---> reg and signup are executed
# ## pytest test_sain.py -vs -m="not regression" ---> login and logout are executed
# ########################################################################################################################

@pytest.mark.regression
class TestSample:

    @pytest.mark.sanity
    def test_login(self):
        print("login executing")

    def test_reg(self):
        print("reg executing")

    @pytest.mark.smoke
    def test_signup(self):
        print("signup executing")

    def test_logout(self):
        print("logout executing")

# # In terminal
# # pytest test_sain.py -vs -m="sanity"  ---> login is executed
# # pytest test_sain.py -vs -m="smoke"   ---> signup is executed
# # pytest test_sain.py -vs -m="regression" ---> login, reg, signup, logout are executed
# ## pytest test_sain.py -vs -m="sanity and smoke" ---> 0 selected
# ## pytest test_sain.py -vs -m="sanity and regression" ---> login is executed
# ## pytest test_sain.py -vs -m="smoke and regression" ---> signup is executed
# ## pytest test_sain.py -vs -m="sanity or smoke" ---> login and signup are executed
# ## pytest test_sain.py -vs -m="sanity or regression" ---> login, reg, signup, logout are executed
# ## pytest test_sain.py -vs -m="regression or smoke" ---> login , reg, signup, logout are executed
# ## pytest test_sain.py -vs -m="not smoke" ---> login, reg and logout are executed
# ## pytest test_sain.py -vs -m="not sanity" ---> reg, signup and logout are executed
# ## pytest test_sain.py -vs -m="not regression" ---> 0 selected









