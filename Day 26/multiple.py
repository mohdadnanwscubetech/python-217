
class Shape :
    def area(self) :
        print("area of shape")

class Rectangle :
    def rectarea(self) :
        print("Rectangele area ")


class Circle (Shape , Rectangle):

    def circlearea (self) :
        print("Area od circle ")        


c = Circle()

c.circlearea()

c.rectarea()

c.area()