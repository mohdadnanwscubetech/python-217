class Father :

    def work(self) :
        print("father method")
        

class Dauter(Father) :

    def cook(self) :
        print("Mother class method")



class Child(Father) :
    def play(self) :
        print("Child method")




c = Child()

m = Mother()

m.work()
m.cook()

c.work()
c.play()


