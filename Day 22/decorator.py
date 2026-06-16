def show(func):
    def inner():
        print("Thanks for using this function")
        func()
        print("Thanks for using this function")

    return inner


@show
def add() :
    

    print(34+34)

@show
def multi() :
    print(34*4)
   

@show
def sub() :
    print(34-20)
  

@show
def dev() :
    print(34/3)
  

add()
sub()
multi()
dev()
