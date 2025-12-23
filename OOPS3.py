
class Dog:
    def __init__(self, name):
        self.name = name

    def display_name(self):
        print(f"Dog's Name: {self.name}")

class Labrador(Dog):
    def sound(self):
        print("Labrador woofs")

# Multilevel Inheritance
class GuideDog(Labrador):
    def guide(self):
        print(f"{self.name}Guides the way!")

guide_dog = GuideDog("Max")
guide_dog.display_name()
guide_dog.guide()
