print("--- Polymorphism ---")  
class Dog:
    def sound(self): 
        return "Dog Barks" 

class Cat:
    def sound(self): 
        return "Cat Meows" 

d = Dog()
c = Cat()   
print(d.sound())
print(c.sound())    

print("\nThis Output is Produced by Moh Anas !")    