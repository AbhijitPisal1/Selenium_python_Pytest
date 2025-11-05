import unittest
from tests.unit_testing.unittest_scripts.apps.demo import add

class TestDemo(unittest.TestCase):
    def test_add(self):
        add()