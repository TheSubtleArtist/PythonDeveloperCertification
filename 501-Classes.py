# Assignment 1:

"""
Define a class hierarchy representing animals with a parent class Animal
and child classes such as dog, fish and bird. Each subclass animal should have
a name and an age and should have 2 methods defined in it: move(), eat().
The move method needs to be specific for a given animal where as the
eat() method should be generic for all animals. The methods don't need to
do anything except print information about who is doing what.

After creating the class hierarchy, create instances of each of the 3 animals
dog, fish and bird and make them eat and move.

"""

class Animal:

    def __init__(self):
        # init is executed automatically and does not need to be called
        #Accepts attributes for each object using the class
        #self refers to the name of the object to which you want to assign the attributes
        print("Construction Complete")


    def config(self):
        print("Configuiration Complete.")

    def eat(self):
        print("Nom Nom Nom")

    def move(self):
        print("Slide to the left")


class Dog(Animal):

    def __init__(self, dog_age, dog_name):
        Animal.__init__(self)
        self.age=dog_age
        self.name=dog_name

    def move(self):
        print(f"{self.name} is moving on four legs.")

class Fish(Animal):

    def __init__(self, fish_age, fish_name):
        Animal.__init__(self)
        self.age=fish_age
        self.name=fish_name

    def move(self):
        print(f"{self.name} is moving with fins.")

class Bird(Animal):

    def __init__(self, bird_age, bird_name):
        Animal.__init__(self)
        self.age=bird_age
        self.name=bird_name

    def move(self):
        print(f"{self.name} is moving with wings.")

if __name__=='__main__':

    fido = Dog(10, "Scooby")
    willy = Fish(2, "goldie")
    eagle = Bird(3, "word")
    fido.move()
    fido.eat()
    willy.move()
    willy.eat()
    eagle.move()
    eagle.eat()