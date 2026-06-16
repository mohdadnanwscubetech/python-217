items = [{
    "name" : "cola" , 
    "price" : 50
} , 
{
    "name" : "cookies" , 
    "price" : 100
} , 
{
    "name" : "chips" ,
    "price" : 20
}
]


for i in range(len(items)) :
    print(f"{i+1}  Name : {items[i]["name"]}  Price : {items[i]["price"]}")


money = float(input("Enter the money : "))

userchoice = int(input("Enter the choice : "))


if userchoice>0  and userchoice <= len(items) :
    item = items[userchoice-1]

    if money>=item["price"] and money>0 :
        money-= item["price"]

        print("your remaining money is : "  , money)
        print(f"\n   your item is : {item["name"]}")
        
    else :
        print("insufficient ot invalid money ")

else :
    print("Invalid choice ")

