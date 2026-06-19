class Vehicle:
    def __init__(self, name, seating_capacity):
        if seating_capacity < 0:
            raise ValueError("Seating capacity cannot be negative.")
            
        self.name = name
        self.seating_capacity = seating_capacity

    def fare(self):
        return self.seating_capacity * 100

class Bus(Vehicle):
    def fare(self):
        base_fare = super().fare()
        return base_fare * 1.10
try:

    invalid_bus = Bus("Broken Bus", -10)
except ValueError as e:
    print(f"Error caught successfully: {e}")


school_bus = Bus("School Volvo", 50)
print(f"Total Bus fare is: INR {school_bus.fare()}")
