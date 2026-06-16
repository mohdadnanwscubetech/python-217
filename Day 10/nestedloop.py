num = int(input("Enter the number : "))

for n in range(2, num+1 , 2) :
    
    for i in range(1, 11) :

        print(f"{n} x {i} = {n*i}")

    print()    