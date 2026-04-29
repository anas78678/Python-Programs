print("--- Demonstrating Constructor ---")
class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
          
c1 = Car("Toyota", "Fortuner")
print("Car Company :", c1.make)
print("Car Model :", c1.model)

print("\nThis Output is Produced by Moh Anas !")