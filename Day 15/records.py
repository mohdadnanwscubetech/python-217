li = []


while True :
    choice = input("""1.add
2. view 
3. exit : """)
    
    if choice=="1" :
        name = input("Enter your name : ")
        age = input("Enter your age : ")
        gmail = input("Enter your gmail : ")

        print()

        data = {
            "name" : name , 
            "age" : age  , 
            "gmail" : gmail
        }

        li.append(data)

    elif choice =="2" :
        for item in li :
         print(f"Name : {item["name"]} , Age : {item["age"]}")
    elif choice=="3":
        break
    else :
        print("invalid cboice ")