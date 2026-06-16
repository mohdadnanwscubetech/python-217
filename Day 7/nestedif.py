email = "admin@gmail.com"
password = "1234"

usermail = input("Enter the mail id : ")

user_pass = input("Enter the password ")  


if email==usermail :
    if user_pass == password :
        print("Login successfully !")
    else :
        print("password invalid")

else :
    print("email was not exist")    