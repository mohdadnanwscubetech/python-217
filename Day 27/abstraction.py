from abc import ABC , abstractmethod 

class Payment(ABC) :

    @abstractmethod
    def pay(self) :
        pass


class UPI(Payment) :

    def pay(self , amount):
       print(amount , " by upi ")


class CreditCard(Payment) :

    def pay(self , amount ):
        print(amount ,  "creditcard")



obj = UPI()

c = CreditCard()

c.pay(3000)


obj.pay(2000)
