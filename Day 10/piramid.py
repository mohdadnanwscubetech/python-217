
rows = 5

for r in range(1, rows+1) :

    for s in range(rows-r) :
        print(" " , end="")

    for star in range(r*2-1) :
        print("*" , end="")

    print()        

for r in range(rows , 0 , -1) :

    for s in range(rows-r) :
        print(" " , end="")

    for star in range(r*2-1) :
        print("*" , end="")

    print()        
