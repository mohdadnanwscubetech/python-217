# li = [1,2,3,4,5,6]



# def iseven(n) :

#     return n%2==0


# li2 = list(filter(lambda n : n%2==0 , li))

# arr = list(map(lambda n : n%2==0 , li))

# print("filter ",li2)

# print("map ",arr)


# # for v in li :

# #     if iseven(v) :
# #         li2.append(v)

# # print(li2)        


li = ["HELLO" , "ws" , "wellcome" , "ADNAN"]


func = set(filter(lambda v : v.isupper() , li) )


print(func)