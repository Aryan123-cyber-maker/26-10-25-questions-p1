class Vehicle:
    def fuel_type(self):
        print("This vehicle uses fuel.")

class Car(Vehicle):
    def fuel_type(self):
        print("This car runs on petrol.")

class ElectricCar(Vehicle):
    def fuel_type(self):
        print("This car runs on electricity ")

class HybridCar(Vehicle):
    def fuel_type(self):
        print("This car uses both petrol and electricity.")

vehicle = Vehicle()
vehicle.fuel_type()  
car = Car()
car.fuel_type()
electric_car = ElectricCar()
electric_car.fuel_type()
hybrid_car = HybridCar()
hybrid_car.fuel_type()



