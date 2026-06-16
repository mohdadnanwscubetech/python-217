num = int(input("enter the number : "))


if num <= 1 :
    print(num , " not a prime number ")
elif num==2 :
    print(num , " is a prime number ")
else :

    for n in range(2 , num) :
        if num%n==0 :
            print(num , " not a prime number " )    
            break
    else :
        print(num , " is a prime  number ")    


