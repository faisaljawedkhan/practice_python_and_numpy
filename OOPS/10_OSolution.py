class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

class Battery:
    def info_battery(self):
        return "This is battery"

class Engine:
    def info_engine(self):
        return "This is engine"

class ElectricCar(Battery, Car, Engine):
    pass

my_car = ElectricCar("Tata", "Safari")

print(my_car.info_battery())
print(my_car.info_engine())
