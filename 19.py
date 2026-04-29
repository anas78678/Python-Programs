print("--- Method Overriding ---")
class Parent:
    def show(self):
        print("Parent method")

class Child(Parent):
    def show(self):
        print("Child method")

obj = Child()
obj.show()

print("\nThis Output is Produced by Moh Anas !")