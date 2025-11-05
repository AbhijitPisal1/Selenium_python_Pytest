class TestClass1:
    @classmethod
    def setup_class(cls):
        print("\nSetup of TestClass")

    @classmethod
    def teardown_class(cls):
        print("\nTeardown of TestClass")

    def setup_method(self, method):
        if method == self.test1:
            print("\nSetting up test1")
        elif method == self.test2:
            print("\nSetting up tets2")
        else:
            print("\nSetting up unkown test")

    def teardown_function(self, method):
        if method == self.test1:
            print("\nTearing down test1")
        elif method == self.test2:
            print("\nTearing down test2")
        else:
            print("\nTearing down unkown test")

    def test1(self):
        print("Executing test1")
        assert True

    def test2(self):
        print("Executing test2")
        assert True


"""
output :

Setup of TestClass
Setting up test1
Executing test1
Setting up tets2
Executing test2
Teardown of TestClass

"""