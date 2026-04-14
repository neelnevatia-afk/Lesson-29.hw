class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print(f"Vehicle: {self.brand} {self.model}")

# Child class
class Bus(Vehicle):
    def __init__(self, brand, model, capacity):
        # Call the parent constructor
        super().__init__(brand, model)
        self.capacity = capacity

    def display_info(self):
        # Extend the parent method
        super().display_info()
        print(f"Capacity: {self.capacity} passengers")

    def is_full(self, passengers):
        return passengers >= self.capacity

# Example usage
school_bus = Bus("Tata", "Starbus", 50)
school_bus.display_info()

print("Is the bus full?", school_bus.is_full(55))  # Output: True
