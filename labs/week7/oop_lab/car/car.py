class Car:
    """A simple model of a car."""
    def __init__(self, make, model, year): # constructor method
        self.make = make    # create attributes on this object
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        return f"{self.year} {self.make.title()} {self.model.title()}"

    def drive(self, km):
        """Add km to the odometer; refuse negative values."""
        if km < 0:
            print("You can't drive negative kilometers!")
            return
        self.odometer_reading += km
    def __str__(self):
        return f"{self.get_descriptive_name()} ({self.odometer_reading} km)"
    def __repr__(self):
        return f"Car({self.make!r}, {self.model!r}, {self.year!r})"

#%%
my_car = Car("audi", "a4", 2024)    # create an object (an instance)
my_car.drive(120)
my_car.drive(-5)
print(my_car.get_descriptive_name())
print(my_car.make, my_car.year)     # read attributes with a dot
print(my_car.odometer_reading)
print(my_car)
print([my_car])       # a list shows each item's __repr__

#%%
class Battery:
    def __init__(self,kwh=75):
        self.kwh = kwh
#%% subclass, inheritance
class ElectricCar(Car): # inherits from Car
    def __init__(self, make, model, year, battery_kwh=75):
        # subclass constructor
        super().__init__(make, model, year) # parent's setup
        self.battery_kwh = Battery(battery_kwh) # then what's new
    def fill_gas_tank(self): # override
        print("This car doesn't have a gas tank!")
#%% 
garage = [Car("audi", "a4", 2024),
ElectricCar("nissan", "leaf", 2023, 40)]
for car in garage:
    car.fill_gas_tank() # each runs its own
