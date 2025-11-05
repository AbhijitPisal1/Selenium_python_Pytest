import pytest

def fizzBuzz(value):
    if isMultiple(value, 3):
        if isMultiple(value, 5):
            return "FizzBuzz"
        return "Fizz"
    if isMultiple(value, 5):
        return "Buzz"
    return str(value)


def test_canCallFizzBuzz():
    fizzBuzz(1)

def returnFizzBuzz(value, expected):
    retVal = fizzBuzz(value)
    assert retVal == expected

def isMultiple(value, mod):
    return (value % mod) == 0
def test_return_1_With_1_Passed_In():
    returnFizzBuzz(1,'1')

def test_return_2_With_2_Passed_In():
    returnFizzBuzz(2, '2')

def test_return_Fizz_With_3_Passed_In():
    returnFizzBuzz(3, 'Fizz')

def test_return_Buzz_With_5_Passed_In():
    returnFizzBuzz(5, 'Buzz')

def test_return_Fizz_With_Multiple_Of_3_Passed_In():
    returnFizzBuzz(6, "Fizz")

def test_return_Buzz_With_Multiple_Of_5_Passed_In():
    returnFizzBuzz(10, "Buzz")

def test_return_FizzBuzz_With_Multiple_Of_3_and5_Passed_In():
    returnFizzBuzz(15, "FizzBuzz")