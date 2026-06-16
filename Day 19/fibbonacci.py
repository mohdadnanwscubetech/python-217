def fibbo(num) :

    if num<=1 :
        return  num
    else :
        return fibbo(num-1) + fibbo(num-2)
    

print(fibbo(5))    