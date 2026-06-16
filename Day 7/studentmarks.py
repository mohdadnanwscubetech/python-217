python = float(input("Enter the marks of python : "))
java = float(input("Enter the marks of java : "))
javascript = float(input("Enter the marks of javascript : "))


if python<=100 and java<=100 and javascript<=100 :
    total = python+java+javascript

    per = (total/300) * 100

    print("your total marks obtain : " , total , "\n")
    print("pecentage gain : " , per , "\n")


    if per>=90 :
        print("Grade A ")
    elif per >= 60 :
        print("Grade B")
    elif per >= 45 :
        print("Grade C" )
    else :
        print("Fail ")            
else :
    print("invalid marks ")