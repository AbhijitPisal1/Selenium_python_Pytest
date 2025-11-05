import pytest

@pytest.fixture()
def setup1():
    print("\n*_____Setup 1_____*")
    yield
    print("\n*_____Teardown 1_____*")


def test1(setup1):
    print("\nExecuting test 1")
    assert True


@pytest.mark.usefixtures("setup1")
def test2():
    print("\nExecuting test 2")
    assert True


@pytest.fixture()
def setup2(request):
    print("\n*_____Setup 2_____*")

    def teardown_a():
        print("\n*_____Teardown A_____*")

    def teardown_b():
        print("\n*_____Teardown B_____*")

    request.addfinalizer(teardown_a)
    request.addfinalizer(teardown_b)


def test3(setup2):
    print("\nExecuting test 3")
    assert True


@pytest.fixture(params=[1,2,3])
def setupData(request):
    val = request.param
    print("\n Setup val= {}".format(val))
    return val

def test4(setupData):
    print(f"\nExecuting test for setup value = {setupData}")
    assert True