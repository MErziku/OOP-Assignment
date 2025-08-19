class Vehicle:
    def move(self):
        raise NotImplementedError

class Car(Vehicle):
    def move(self):
        return "Driving on the road 🚗"

class Plane(Vehicle):
    def move(self):
        return "Flying through the sky ✈️"

class Boat(Vehicle):
    def move(self):
        return "Sailing on water ⛵"

# Usage
transport = [Car(), Plane(), Boat()]
for t in transport:
    print(t.move())