num = int(input("value : "))

total = 0


count = 1  

while count<=num :
    
    if count%2==0 :
        print(count)
        total+=count

    count +=1       \
    
print(total  , " total ")    