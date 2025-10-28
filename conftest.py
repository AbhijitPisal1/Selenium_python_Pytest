import os
import pytest

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

@pytest.fixture()
def commonfixture():
    print("this is a fixture method inside conftest file")

@pytest.fixture()
def dataLoad():
    print("user profile data is being created")
    return ["test", "user1", "testuser1@example.com"]

@pytest.fixture(params=[('chrome','user1'),('firefox','user2'), 'IE'])
def crossBrowser(request):
    return request.param


driver = None

def pytest_addoption(parser):
    # 'addoption' adds a custom command-line option '--browser_name'
    # This allows selection of the browser at runtime using CLI
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )


@pytest.fixture( scope="function" )
def browserInstance(request):
    # 'request' is a built-in pytest fixture providing access to test context and config
    # Here, it's used to fetch the value of '--browser_name' passed via CLI
    global driver
    browser_name = request.config.getoption( "browser_name" )
    service_obj = Service()
    if browser_name == "chrome":  #firefox
        driver = webdriver.Chrome( service=service_obj )
    elif browser_name == "firefox":
        driver = webdriver.Firefox( service=service_obj )

    driver.implicitly_wait( 5 )
    driver.get( "https://rahulshettyacademy.com/loginpagePractise/" )
    yield driver  #Before test function execution
    driver.close()  #post your test function execution


@pytest.hookimpl( hookwrapper=True )
def pytest_runtest_makereport(item):
    """
        Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
        :param item:
        """
    pytest_html = item.config.pluginmanager.getplugin( 'html' )
    outcome = yield
    report = outcome.get_result()
    extra = getattr( report, 'extra', [] )

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr( report, 'wasxfail' )
        if (report.skipped and xfail) or (report.failed and not xfail):
            reports_dir = os.path.join( os.path.dirname( __file__ ), 'reports' )
            file_name = os.path.join( reports_dir, report.nodeid.replace( "::", "_" ) + ".png" )
            print( "file name is " + file_name )
            _capture_screenshot( file_name )
            if file_name:
                html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>' % file_name
                extra.append( pytest_html.extras.html( html ) )
        report.extras = extra


def _capture_screenshot(file_name):
    if driver is not None:
        driver.get_screenshot_as_file(file_name)
    else:
        print(f"Skipping screenshot, no driver available for {file_name}")

"""
    What is a fixture?
    ------------------
    - A fixture in pytest is a reusable piece of code used to set up and tear down test environments.
    - Fixtures help reduce redundancy by centralizing common setup logic.
    - They can perform actions before and/or after a test function runs (e.g., setting up databases, initializing browsers, or cleaning up files).
    - To use a fixture in a test, simply include the fixture's name as a parameter in the test function.

    Example:
        def test_example(commonfixture):
            # This test will automatically use the 'commonfixture' setup
            pass

    Why use conftest.py?
    ---------------------
    - The `conftest.py` file is a special configuration file used by pytest to share fixtures across multiple test files.
    - Fixtures defined in `conftest.py` are automatically discovered and made available to all test modules in the same directory and subdirectories.
    - It allows for centralized fixture management without the need for import statements in individual test files.
    - This is particularly useful for:
        - Global environment setups (e.g., starting a web server or initializing app state)
        - Configuration and shared utilities for large test suites

    Best Practices:
    ---------------
    - Use `conftest.py` for fixtures that are needed across multiple test files.
    - Keep fixture logic clean and well-documented.
    - Use fixture scopes (e.g., function, class, module, session) to control fixture lifespan.

    Scopes Example:
        @pytest.fixture(scope="session")
        def session_setup():
            # This fixture runs once per test session
            pass
        
    scope = "function" --> runs once before each test function (default) -- real time example use case :
    scope = "class"    --> runs once before any test method in a class
    scope = "module"   --> runs once per Python file (test module)
    scope = "package"  --> runs once per test package (requires pytest 7.0+)
    scope = "session"  --> runs once before the test session starts, tears down at the end
    """
