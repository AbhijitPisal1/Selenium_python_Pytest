import unittest
from tests.unit_testing.unittest_scripts.apps.car import Car


class TestCarFunctionality(unittest.TestCase):
    def setUp(self):
        self.car1 = Car("VW", "Passat", "2017")

    def test_start_the_car(self):
        self.car1.start()
        self.assertTrue(self.car1.isEngineStarted)

    def test_aceleration(self):
        self.car1.accelerate(10)
        self.assertEqual(self.car1.speed, 10)

    def test_check_default_seating_capacity(self):
        self.assertEqual(self.car1.seating_capacity, 5)

    def test_stop_the_car(self):
        self.car1.start()
        self.car1.stop()
        self.assertEqual(self.car1.isEngineStarted, False)

    def test_car_breaks(self):
        self.car1.start()
        self.assertEqual(self.car1.isEngineStarted, True)
        Duration_of_braking = 3
        self.car1.accelerate(10)
        self.car1.accelerate(20)
        self.car1.accelerate(25)
        self.car1.apply_breaks(Duration_of_braking)
        self.assertEqual(self.car1.speed, (55 - Duration_of_braking * self.car1.decrease_in_speed_per_second_of_breaks))

    def test_check_usb_port(self):
        self.assertEqual(self.car1.usb_port, False)

    def test_check_premum_USB_port(self):
        self.car1.usb_port = True
        self.assertTrue(self.car1.usb_port)

