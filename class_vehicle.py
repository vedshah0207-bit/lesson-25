class vehicle:
    def __init__(self, max_speed, mileage):
            self.max_speed = max_speed
            self.mileage = mileage
            
obj1 = vehicle(270, 1000)

print("Vehicle Top Speed:", obj1.max_speed, "\nVehicle Mileage", obj1.mileage)