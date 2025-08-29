# Activity 2: Polymorphism Challenge
class Animal:
    def move(self):
        print("This animal moves in some way.")

class Dog(Animal):
    def move(self):
        print("Dog is running 🐕")

class Bird(Animal):
    def move(self):
        print("Bird is flying 🕊️")

class Fish(Animal):
    def move(self):
        print("Fish is swimming 🐟")
if __name__ == "__main__":
    animals = [Dog(), Bird(), Fish()]
    for animal in animals:
        animal.move()
