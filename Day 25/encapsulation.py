class Person :

    def __init__(self , name , password  ):
        

      self.name = name
      self.__password = password


    def __show(self) :
      return self.__password



p = Person("rohit" , "rohit1234")    

print(p.name)

# print(p.__password)


print(p.__show())
