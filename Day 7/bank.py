accountNo = "123456789"

pin = "6666"

userAct = input("Enter the account no  : ")

userpin = input("Enter the pin   : ")


if accountNo==userAct :
    if userpin==pin :
        print("now you can access your account ")
    else :
        print("invalid pin")
else :
    print("Invalid account no")