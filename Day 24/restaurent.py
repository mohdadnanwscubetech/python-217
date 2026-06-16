class Restaurent :
    def __init__(self , name , cuisine , status):
        self.name = name 
        self.cuisine_type = cuisine
        self.status = status


    def details(self) :
        print(self.name)
        print(self.cuisine_type)

    def open_restaurant(self) :

        if self.status :
            print(self.name , "  is open")
        else :
            print(self.name  , " was closed")  


r = Restaurent("ws" , "south indian" , True)

r.details()

r.open_restaurant()
        