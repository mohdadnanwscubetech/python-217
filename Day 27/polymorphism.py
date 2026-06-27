class Animal :

    def eat(self) :
        print("Animal eats")


class Dog(Animal) :

    def eat(self) :
        print("Dog eats")


class Pet(Dog) :

    def eat(self) :
        print("pet eats")

    def eat(self ) :
        print("hello")    



p = Pet()

p.eat()
