import unittest
from calculator import add,division

class TestAddition(unittest.TestCase):
    def test_addition_true(self):
        self.assertEqual(add(5,7),12)
    def test_addition_false(self):
        self.assertNotEqual(add(7,8),13)
    def test_addition_type_error(self):
        with self.assertRaises(TypeError):
            add("5",7)
class TestDivision(unittest.TestCase):
    def test_divide(self):
        self.assertEqual(division(12,3),4)
    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            division(12,0)

def create_test_suite():
    suite=unittest.TestSuite()
    suite.addTest(TestAddition("test_addition_true"))
    suite.addTest(TestAddition("test_addition_false"))
    suite.addTest(TestAddition("test_addition_type_error"))
    suite.addTest(TestDivision("test_divide"))
    suite.addTest(TestDivision("test_division_by_zero"))
    return suite

if __name__=="__main__":
    runner=unittest.TextTestResult(verbosity=2)#TextTestRunner
    runner.run(create_test_suite())


# PS C:\APPClass> python -m unittest test_suite.py -v
# test_addition_false (test_suite.TestAddition.test_addition_false) ... ok
# test_addition_true (test_suite.TestAddition.test_addition_true) ... ok
# test_addition_type_error (test_suite.TestAddition.test_addition_type_error) ... ok
# test_divide (test_suite.TestDivision.test_divide) ... ok
# test_division_by_zero (test_suite.TestDivision.test_division_by_zero) ... ok

# ----------------------------------------------------------------------
# Ran 5 tests in 0.001s

# OK


# PS C:\APPClass> python -m unittest test_suite.TestAddition -v
# test_addition_false (test_suite.TestAddition.test_addition_false) ... ok
# test_addition_true (test_suite.TestAddition.test_addition_true) ... ok
# test_addition_type_error (test_suite.TestAddition.test_addition_type_error) ... ok

# ----------------------------------------------------------------------
# Ran 3 tests in 0.001s

# OK

# PS C:\APPClass> python -m unittest test_suite.TestAddition.test_addition_true -v
# test_addition_true (test_suite.TestAddition.test_addition_true) ... ok

# ----------------------------------------------------------------------
# Ran 1 test in 0.000s

# OK

