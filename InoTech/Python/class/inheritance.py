# Parent/Base class
class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.mileage = 0
    
    def drive(self, miles):
        self.mileage += miles
        return f"Driven {miles} miles. Total mileage: {self.mileage}"
    
    def get_info(self):
        return f"{self.year} {self.brand} {self.model}"

# Child class 1
class Car(Vehicle):
    def __init__(self, brand, model, year, num_doors):
        # Call parent constructor
        super().__init__(brand, model, year)
        self.num_doors = num_doors
        self.fuel_type = "gasoline"
    
    # Override parent method
    def get_info(self):
        return f"{super().get_info()} with {self.num_doors} doors"
    
    # Add new method
    def honk(self):
        return "Beep beep!"

# Child class 2
class ElectricCar(Car):
    def __init__(self, brand, model, year, num_doors, battery_capacity):
        super().__init__(brand, model, year, num_doors)
        self.battery_capacity = battery_capacity  # in kWh
        self.fuel_type = "electric"
    
    # Override parent method
    def get_info(self):
        return f"{super().get_info()} (Electric, {self.battery_capacity}kWh)"
    
    # Add new method
    def charge(self):
        return "Charging the battery..."

# Using inheritance
my_car = Car("Toyota", "Camry", 2022, 4)


my_ev = ElectricCar("Tesla", "Model 3", 2023, 4, 75)

print(my_car.get_info())  # 2022 Toyota Camry with 4 doors
print(my_ev.get_info())   # 2023 Tesla Model 3 with 4 doors (Electric, 75kWh)
print(my_car.honk())      # Beep beep!
print(my_ev.drive(100))   # Driven 100 miles. Total mileage: 100