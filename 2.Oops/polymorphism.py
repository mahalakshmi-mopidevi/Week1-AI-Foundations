# Polymorphism Example

class Bird:
    def sound(self):
        print("Birds chirp.")

class Cat:
    def sound(self):
        print("Cats meow.")

b = Bird()
c = Cat()

b.sound()
c.sound()