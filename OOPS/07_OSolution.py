class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    @staticmethod
    def car_desc():
        return "Car is a means of transport."
    
my_car = Car("Mahindra", "Thar")
print(Car.car_desc())