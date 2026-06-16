rows = 5 

for r in range(1, rows+1) :

    for s in range(rows-r) :
        print(" " , end="")

    for star in range(r) :
        print("*" , end="")

    print()        