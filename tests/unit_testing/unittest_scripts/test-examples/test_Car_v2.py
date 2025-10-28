import unittest
from tests.unit_testing.unittest_scripts.apps.car import Car


class TestCarFunctionality(unittest.TestCase):
    def test_start_the_car(self):
        car1 = Car("VW", "Passat", "2017")
        car1.start()
        self.assertTrue(car1.isEngineStarted)

    def test_aceleration(self):
        car1 = Car("VW", "Passat", "2017")
        car1.accelerate(10)
        self.assertEqual(car1.speed, 10)

    def test_check_default_seating_capacity(self):
        car1 = Car("VW", "Passat", "2017")
        self.assertEqual(car1.seating_capacity, 5)

    def test_stop_the_car(self):
        car1 = Car("VW", "Passat", "2017")
        car1.start()
        car1.stop()
        self.assertEqual(car1.isEngineStarted, False)

    def test_car_breaks(self):
        car1 = Car("VW", "Passat", "2017")
        car1.start()
        self.assertEqual(car1.isEngineStarted, True)
        Duration_of_braking = 3
        car1.accelerate(10)
        car1.accelerate(20)
        car1.accelerate(25)
        car1.apply_breaks(Duration_of_braking)
        self.assertEqual(car1.speed, (55 - Duration_of_braking * car1.decrease_in_speed_per_second_of_breaks))

    def test_check_usb_port(self):
        car1 = Car("VW", "Passat", "2017")
        self.assertEqual(car1.usb_port, False)

    def test_check_premum_USB_port(self):
        car1 = Car("VW", "Passat", "2017")
        car1.usb_port = True
        self.assertTrue(car1.usb_port)

