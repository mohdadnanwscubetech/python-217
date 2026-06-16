class Mobile :

    brand = "samsung"
    price = "37000"


    def call(s , num) :
        print(num , " Calling....")

    def details(self ) :
        print(f"brand : {self.brand}  , Price : {self.price}")



m = Mobile()

m.call(1234567890)

m.details()