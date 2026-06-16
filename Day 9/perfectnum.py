num = int(input("enter the number : "))

total = 0


for v in range(1 , num) :
    if num%v==0 :
       
        total+=v

if total==num :
    print(num  , " is a perfect number ")
else :
    print(num  , " is not a perfect number ")      