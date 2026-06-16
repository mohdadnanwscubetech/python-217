
def mysequence(start , end , case="l") :

    if case=="l" :
        start = start.lower()
        end = end.lower()
    elif case == "u" :
        start = start.upper()
        end = end.upper()
    else :
        return "invalid case"    



    for v in range(ord(start) , ord(end) +1) :
       yield chr(v)



li = list(mysequence("a" , "C"))

# mysequence("a" , "d" )


print(li)