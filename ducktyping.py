class Dog:
    def make_sound(self):
        return "Woof!"

class Cat:
    def make_sound(self):
        return "Meow!"

def animal_sound(animal):
    return animal.make_sound()

print(animal_sound(Dog()))  # Outputs: Woof!
print(animal_sound(Cat()))  # Outputs: Meow!