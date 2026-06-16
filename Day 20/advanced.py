def add (a,b) :
    return a+b


x = lambda a,b : a+b


# print(x(5,10))


def square(num) :
    return num*num


sqr = lambda n : n*n


# print(sqr(5))

# print(square(5))


def iseven(num) :

    return num%2==0


even = lambda n : n%2==0 and n>0

print(even(0))

# print(iseven(5))

    # if num%2==0 :
    #     return True
    # else :
    #     False