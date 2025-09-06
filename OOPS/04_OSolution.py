class Car:
    def __init__(self, brand, model):
        self.__brand = brand
        self.model = model
    
    def full_name(self):
        return f"{self.__brand} {self.model}"
    
    # Getter
    def get_brand(self):
        return self.__brand
    
my_car = Car("Tata", "Nixon")

print(my_car.get_brand())