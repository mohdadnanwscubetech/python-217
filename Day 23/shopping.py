class ShoppingCart :

    items = []

    def add_item(self , name , price) :

        self.items.append({
            "name" : name , 
            "price" : price
        })

        print(name  , " is added ")
        print(self.items)


    def remove_item(self ) :

        for i in range(len(self.items)) :
            print(f"{i+1}  {self.items[i]["name"]} ,  {self.items[i]["price"]}")


        choice =  int(input("Enter the item number which you want to remove : "))

        if  choice>0 and choice<=len(self.items) :

            item = self.items[choice-1] 

            print(item["name"] , " was removed")

            self.items.remove(item)
            
        else  :
            print("invalid")

        print(self.items)    


    def get_total(self) :

        total = 0

        for v in self.items:
            total+= v["price"]


        print("Total bill is : " , total)        


s = ShoppingCart()

s.add_item("chips" , 40)
s.add_item("cookies" , 100)
s.add_item("cola" , 150)

s.remove_item()


s.get_total()