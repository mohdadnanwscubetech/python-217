class Product:
    def __init__(self , name , price):
        self.name = name 
        self.price = price


class Customer :

    def __init__(self , name , gmail):
        self.name = name 
        self.gmail= gmail



class Order :
    def __init__(self , name , gmail):
        self.customer = Customer(name , gmail)
        self.products = []

        
        

    def add_product(self , product) :
        self.products.append(product) 

        print(product.name  , " was added ")


        

    def get_total(self) :
        total = 0 

        for i in self.products :
            total+= i.price

        return total

    def reciept(self) :
        print("-----------Reciept----------------\n")
        for p in self.products :
            print(f"{p.name}   {p.price}")

        print(f"\n total amount   {self.get_total()}")    



o = Order("adnan" , "adnan@gmail.com")

p1 = Product("cola" , 200)
p2 = Product("chips" , 50)
p3 = Product("cookies" , 150)

o.add_product(p1)
o.add_product(p2)
o.add_product(p3)


o.reciept()
