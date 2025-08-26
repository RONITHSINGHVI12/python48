class BMW:
    def __init__(self, fuel_type, max_speed):
        self.fuel_type = fuel_type
        self.max_speed = max_speed

    def fuel_type(self):
        return f"BMW fuel type: {self.fuel_type}"

    def max_speed(self):
        return f"BMW max speed: {self.max_speed} km/h"


class Ferrari:
    def __init__(self, fuel_type, max_speed):
        self.fuel_type = fuel_type
        self.max_speed = max_speed

    def fuel_type(self):
        return f"Ferrari fuel type: {self.fuel_type}"

    def max_speed(self):
        return f"Ferrari max speed: {self.max_speed} km/h"


# Polymorphism in action:
def display_car_info(car):  # This function works with both BMW and Ferrari objects
    print(car.fuel_type())
    print(car.max_speed())


# Create instances of both classes
bmw = BMW("Petrol", 250)
ferrari = Ferrari("Petrol", 340)

# Demonstrate polymorphism
display_car_info(bmw)
print("-" * 20)
display_car_info(ferrari)

