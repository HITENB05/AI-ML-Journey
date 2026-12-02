# Create a parent class Vehicle with an __init__ method that takes brand as input.
# Add a method display_brand() that prints the vehicle's brand.
# Create a child class Car that inherits from Vehicle.

class Vehicle:
  def __init__(self, brand):
   self.brand = brand
  def display_brand(self):
    print("Brand of the car is", self.brand)

class Car(Vehicle):
   pass

c1 = Car("Suzuki")
c1.display_brand()