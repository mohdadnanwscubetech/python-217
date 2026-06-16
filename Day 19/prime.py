def isprime(num , i=2) :

    if num==1 :
        return False
    
    if num == 2 :
        return True
    
    if num==i :
        return True
    
    if num%i==0 :
        return False
    
    return isprime(num , i+1)

print(isprime(2))