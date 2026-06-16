li = []


for v in range(3) :

    name = input("Enter your name : ")
    age = input("Enter your age : ")
    gmail = input("Enter your gmail : ")


    print()


    data = {
        "name" : name ,
        "age" : age , 
        "gamil" : gmail    
                }
    
    li.append(data)


for item in li :
    print(f"Name : {item["name"]} , Age : {item["age"]}")
