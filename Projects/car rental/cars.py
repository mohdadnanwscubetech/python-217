cars = [
    {
        "name" : "thar" , 
        "ID" : 1 , 
        "price" : 2000 , 
        "avalaible" : True
    }
    ,
    {
        "name" : "alto" , 
        "ID" : 2 , 
        "price" : 1000 , 
        "avalaible" : False
    }
    ,{
        "name" : "scorpio" , 
        "ID" : 3 , 
        "price" : 2200 , 
        "avalaible" : True
    }
]


def availabecars() :

        for car in cars:
            if car["avalaible"] :
                print(f"ID : {car["ID"]}  Name : {car["name"]} Price : {car["price"]}")


def rentCar() :
    choice = int(input("Enter the car id which you want to rent : "))

    for car in cars :
            if choice == car["ID"] :
                if car["avalaible"] :
                   car["avalaible"] = False
                   print(f"ID : {car["ID"]}  Name : {car["name"]} Price : {car["price"]} \n")

                   print("car reneted successfully")

                else :
                    print(f"{car['name']}  was not availabe ")

                break

    else :
            print("car was not found ")      


def returncar() :
    choice =  int(input("Enter the id of car for return : "))

    for car in cars :
            if choice==car["ID"] :
                if not car["avalaible"] :
                    car["avalaible"] =  True

                    print(f"ID : {car["ID"]}  Name : {car["name"]} Price : {car["price"]} \n")

                    print("car returned successfully")

                else  :
                    print(f"{car['name']} was not rented")

                break

    else :

            print("car was not found ")      


while True :


    userchoice  = input("""1. show available cars
2 . Rent a car 
3 . Return a car 
4 . Exit : """)
    
    if userchoice == "1" :
        availabecars()
    elif userchoice=="2" :

      rentCar()  
        


    elif userchoice=="3" :
        rentCar()


    elif userchoice=="4" :
        print("Exiting...")
        break
    else :
        print("Invalid  choice ")