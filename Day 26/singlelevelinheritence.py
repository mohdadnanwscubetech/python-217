class  Parent :

    __name = "rohit"

    def work(self) :
        print("working")


class Child(Parent):

    def play(self) :
        print(self.__name, "playing")


c = Child()

c.play()

c.work()



