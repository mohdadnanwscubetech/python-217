class Student :

    age = 30

    def __init__(self , name , roll_no , age):
        self.name = name
        self.roll_no =roll_no
        self.age = age
        print(self.name , self.roll_no , self.age , "constructor call")

    



    def show(self) :
        print(self.name , self.roll_no)




obj = Student("adnan" , 23 , 50)

obj2 = Student("rohit" , 2 , 100)


print(obj.age)

