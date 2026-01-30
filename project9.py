class Vehicle:
    def __init__(self, name):
        self.name = name

class Bus(Vehicle):
    def __init__(self, name, passengers, fare_per_person):
        super().__init__(name) 
        self.passengers = passengers
        self.fare_per_person = fare_per_person

    def total_fare(self):
        return self.passengers * self.fare_per_person

my_bus = Bus("City Bus", 30, 50)
print("Bus Name:", my_bus.name)
print("Total Fare:", my_bus.total_fare())
