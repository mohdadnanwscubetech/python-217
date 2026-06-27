class Addition :

    def add(self , *nums) :
    #  final = 0
    #  for v in nums :

    #     final+=v
    #  return final

       return sum(nums)




obj =  Addition()


print(obj.add(23,45,778,90))
print(obj.add(23,45))
print(obj.add(23,45,90))
# print(obj.add("as" , "ws" , "adnan" ))
