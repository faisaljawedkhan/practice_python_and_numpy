class Car:

    total_car = 0

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        Car.total_car += 1


# my_car = Car("Tata", "Nixon")
my_car_1 = Car("Mahindra", "Thar")
my_car_2 = Car("Mahindra", "Bolero")

print(Car.total_car)