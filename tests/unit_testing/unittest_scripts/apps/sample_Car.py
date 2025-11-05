import requests

class Car:
    def __init__(self, model):
        self.model = model
        self.speed = 0

    def accelerate(self):
        traffic = requests.get("https://trafficapi.com/check").json()
        if traffic["status"] == "clear":
            self.speed += 10
        return self.speed