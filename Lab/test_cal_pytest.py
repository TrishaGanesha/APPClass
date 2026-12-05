from calculator import add,division,subtract
import pytest
@pytest.mark.smoke

def test_add_positive_numbers():
    assert add(2,3)==5
def test_add_negative_numbers():
    assert add(-2,-3)==-5
def test_divide():
    assert division(10,2)==5

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        assert division(10,0)==0

# PS C:\APPClass> python -m pytest test_cal_pytest.py -v
# ============================================ test session starts ============================================
# platform win32 -- Python 3.14.7, pytest-9.2.0, pluggy-1.7.0 -- C:\Program Files\Python314\python.exe
# cachedir: .pytest_cache
# rootdir: C:\APPClass
# collected 4 items                                                                                            

# test_cal_pytest.py::test_add_positive_numbers PASSED                                                   [ 25%]
# test_cal_pytest.py::test_add_negative_numbers PASSED                                                   [ 50%]
# test_cal_pytest.py::test_divide PASSED                                                                 [ 75%]
# test_cal_pytest.py::test_divide_by_zero PASSED                                                         [100%]

# ============================================= 4 passed in 0.21s =============================================


# PS C:\APPClass> python -m pytest test_cal_pytest.py::test_add_positive_numbers -v
# ============================================ test session starts ============================================
# platform win32 -- Python 3.14.7, pytest-9.2.0, pluggy-1.7.0 -- C:\Program Files\Python314\python.exe
# cachedir: .pytest_cache
# rootdir: C:\APPClass
# collected 1 item                                                                                             

# test_cal_pytest.py::test_add_positive_numbers PASSED                                                   [100%]

# ============================================= 1 passed in 0.19s =============================================


# PS C:\APPClass> python -m unittest discover -s . -v
# test_addition_false (test_suite.TestAddition.test_addition_false) ... ok
# test_addition_true (test_suite.TestAddition.test_addition_true) ... ok
# test_addition_type_error (test_suite.TestAddition.test_addition_type_error) ... ok
# test_divide (test_suite.TestDivision.test_divide) ... ok
# test_division_by_zero (test_suite.TestDivision.test_division_by_zero) ... ok

# ----------------------------------------------------------------------
# Ran 5 tests in 0.001s

# OK
# PS C:\APPClass> python -m unittest discover        
# .....
# ----------------------------------------------------------------------
# Ran 5 tests in 0.001s

# OK
# PS C:\APPClass> python -m unittest discover -s test_suite   
# .....
# ----------------------------------------------------------------------
# Ran 5 tests in 0.001s

# OK
