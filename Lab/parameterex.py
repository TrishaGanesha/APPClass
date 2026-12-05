import pytest
def is_even(number):
    return number%2==0

@pytest.mark.parametrize(
    "number,expected",[(2,True),(7,False),(0,True),(-4,True),(-3,False),],)
def test_is_even(number,expected):
    assert is_even(number)==expected
# PS C:\APPClass> python -m pytest parameterex.py -v                               
# ============================================ test session starts ============================================
# platform win32 -- Python 3.14.7, pytest-9.2.0, pluggy-1.7.0 -- C:\Program Files\Python314\python.exe
# cachedir: .pytest_cache
# rootdir: C:\APPClass
# collected 5 items                                                                                            

# parameterex.py::test_is_even[2-True] PASSED                                                            [ 20%]
# parameterex.py::test_is_even[7-False] PASSED                                                           [ 40%]
# parameterex.py::test_is_even[0-True] PASSED                                                            [ 60%]
# parameterex.py::test_is_even[-4-True] PASSED                                                           [ 80%]
# parameterex.py::test_is_even[-3-False] PASSED                                                          [100%]

# ============================================= 5 passed in 0.22s =============================================
# PS C:\APPClass> 