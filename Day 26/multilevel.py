class Animal :

    def eat(self) :
        print("Animal eats")

class Dog(Animal) :

    def bark(self) :
        print("dog barks")


class Pet(Dog) :

    def play(self) :
        print("pet plays")


a = Animal()

d = Dog()

p = Pet()

# d.bark()
# d.eat()


p.bark()

p.eat()

p.play()
