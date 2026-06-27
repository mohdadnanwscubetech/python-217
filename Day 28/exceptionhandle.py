
# num = int(input("enter the number :"))

# print(1224/0)

# ValueError ZeroDivisionError:

# try :
  
#   num = int(input("enter the number :"))

#   print(num)

# #   print(1224/0)

# except Exception as err :
#   print("error" , err)  


def user() : 

    try :

        num = float(input("enter : "))

        # print(23456/0)

    except ZeroDivisionError :
        print("divide error")    

    except ValueError :

        print("invalid inout please insert the number ")

 
    except SyntaxError :
        print("syntax ")   

    finally :
        print("Thank you for using ")     

user()        





print("hello ")