
def setup_module(module):
    print("\nSetting up Module")

def teardown_module(module):
    print("\nTearing down Module ")

def setup_function(function):
    if function == test1:
        print("\nSetting up test1")
    elif function == test2:
        print("\nSetting up tets2")
    else:
        print("\nSetting up unkown test")

def teardown_function(function):
    if function == test1:
        print("\nTearing down test1")
    elif function == test2:
        print("\nTearing down tets2")
    else:
        print("\nTearing down unkown test")


def test1():
    print("Executing test1")
    assert True

def test2():
    print("Executing test2")
    assert True

"""
flow of execution is:

Setting up Module
Setting up test1
Executing test1
Tearing down test1
Setting up tets2
Executing test2
Tearing down tets2
Tearing down Module
"""