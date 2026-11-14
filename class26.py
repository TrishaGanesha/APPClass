#testing
#unittest,pytest
#test design principles,1.test one thing at a time,2. use  meaningful names,3. repeatability,4. self-validating tests,5. timely tests
#python -m unittest(module) discover -s(start) filename
#-v gives desciption of the test syntax -v verbose mode
#it should start wiht test_ example     
#example of a test case
import unittest
class TestStringMethods(unittest.TestCase):
    def test_upper(self):
        self.assertEqual('foo'.upper(), 'FOO')

    def test_isupper(self):
        self.assertTrue('FOO'.isupper())
        self.assertFalse('Foo'.isupper())

    def test_split(self):
        s = 'hello world'
        self.assertEqual(s.split(), ['hello', 'world'])
        # check that s.split fails when the separator is not a string
        with self.assertRaises(TypeError):
            s.split(2)

#test suites combination of test cases and testing modules at once
#example of a test suite
def suite():
    suite = unittest.TestSuite()
    suite.addTest(TestStringMethods('test_upper'))
    suite.addTest(TestStringMethods('test_isupper'))
    suite.addTest(TestStringMethods('test_split'))
    return suite
if __name__ == '__main__':
    runner=unittest.TextTestRunner()
    runner.run(suite())
#python -m unittest test_suite.py 


#unittest fixtures=reuse the testing data,setup and teardown methods
#setup method is called before each test case and teardown method is called after each test case
#teardown method is used to clean up any resources used in the test case,untested one 
class TestStringMethods(unittest.TestCase):
    def setUp(self):
        # setup code here
        self.test_string = 'hello world'

    def tearDown(self):
        # teardown code here
        pass

    def test_upper(self):
        self.assertEqual(self.test_string.upper(), 'HELLO WORLD')

    def test_isupper(self):
        self.assertFalse(self.test_string.isupper())
        self.assertTrue('HELLO'.isupper())

    def test_split(self):
        self.assertEqual(self.test_string.split(), ['hello', 'world'])


#mock objects=used to simulate the behavior of real objects in a controlled way,used to isolate the code being tested from its dependencies,allowing you to test the code in isolation and control the behavior of the dependencies
#such as database connections, web services,email,current time or other external systems,which can be difficult to set up and control in a test environment
#unittest.mock module provides a way to create mock objects and configure their behavior,allowing you to test the code that interacts with these dependencies without actually invoking them
from unittest.mock import patch
@patch('module_name.ClassName')
def test_method(mock_class):
    # configure the mock object
    mock_instance = mock_class.return_value
    mock_instance.method_name.return_value = 'mocked value'

    # call the method being tested
    result = function_being_tested()

    # assert that the method was called with the expected arguments
    mock_instance.method_name.assert_called_once_with(expected_arg1, expected_arg2)

    # assert that the result is as expected
    assert result == 'expected value'
#test automation=process of automating the execution of tests and the comparison of actual results with expected results,which can help to improve the efficiency and effectiveness of the testing process,reduce the time and effort required for manual testing, and increase the coverage and reliability of the tests
