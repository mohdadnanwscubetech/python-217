from userConfig import User

class ATM :
    def __init__(self ,name , account_no , balance , pin ):
        self.user = User(name , account_no , balance , pin)

    def Login(self) :
        attempt = 3

        while attempt>0 :

            userpin = input("Enter the pin : ")

            if not userpin.isdigit() :
                print("pin must congtain only digits")
                continue

            if len(userpin) !=  4 :
                print("pin must be 4 char")  
                continue

            if self.user._pin == userpin :
                print("-----welcome------------")
                return True
            else :
                attempt-=1

                print("invalid pin and your remainnig attempts is " , attempt)


        else :

            print("too many attemopts and your aaccount is blocked")
            return False


    def options(self) :
        pass
