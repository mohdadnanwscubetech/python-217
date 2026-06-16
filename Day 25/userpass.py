class User :
    def __init__(self , name , password):
        self.name = name 
        self.__password = password

    def check_pass(self , userpass) :

        if userpass==self.__password :
            print("Verified")
            
        else  :
            print("invalid")

    def  change_pass(self , current  , new) :

        if current==self.__password :
            if new!=self.__password  :
                self.__password =   new
            else :
                print("new pass must be diffrent from current ")
        else :
            print("incorrect current password ")



u = User("adnan" , "1234")


u.check_pass("1234")

u.change_pass("1234" , "12345")

u.check_pass("12345")
