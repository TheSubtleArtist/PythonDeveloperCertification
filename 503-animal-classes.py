"""
Animal Class Hierarchy

Problem Statement

Define a class hierarchy representing animals with a parent class Animal and child classes such as Dog, Fish, and Bird. 
Each subclass should have a name and an age, and should define two methods: move() (specific to each animal) and eat() (generic for all animals). 
After creating the class hierarchy, create instances of each animal and make them eat and move.

Requirements

    Create a parent class Animal with a generic eat() method.
    Create subclasses Dog, Fish, and Bird with their own move() methods.
    Each subclass should have name and age attributes.
    Create an instance of each animal and call their move() and eat() methods.
"""

class Animal:

    def __init__(self, name, age):
        print("I've given birth to an Animal")
        self.name = name
        self.age = age

    def eat(self):
        print("Nom Nom Nom")

class Dog(Animal):
    def move(self):
        print("Dog Runs")

class Fish(Animal):
    def move(self):
        print("Fish Swims")

class Bird(Animal):

    def move(self):
        print("Bird Flies")


if __name__ == '__main__':
    fido = Dog("Scooby", 10)
    fido.move()
    fido.eat()
    willy = Fish("goldie", 2)
    willy.move()
    willy.eat()
    eagle = Bird("word", 4)
    eagle.move()
    eagle.eat()