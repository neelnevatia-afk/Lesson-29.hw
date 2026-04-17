class Vehicle:
    def __init__(self, capacity, fare_per_person):
        self.capacity = capacity
        self.fare_per_person = fare_per_person

    def total_fare(self):
        return self.capacity * self.fare_per_person


# Child class
class Bus(Vehicle):
    def __init__(self, capacity, fare_per_person):
        super().__init__(capacity, fare_per_person)

    # Override the total_fare method to add extra charges
    def total_fare(self):
        base_fare = super().total_fare()
        # Suppose buses have 10% maintenance charge
        return base_fare + (0.1 * base_fare)


# Example usage
bus1 = Bus(capacity=50, fare_per_person=100)
print("Total Bus Fare:", bus1.total_fare())
