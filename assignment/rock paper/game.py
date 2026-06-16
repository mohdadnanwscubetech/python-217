import random

userpoints = 0

botpoints = 0 


print("-----------------Welcome to the Game------------------\n")


for i in range(1,4) :
    print(F"----------------ROUND {i} -----------------------------")

    userchoice = input("""1. rock 
2. scissor 
3. Paper                                                   """)
    
    print("Your Choice is : " , userchoice )

    if userchoice in ["rock" , "paper" , "scissor"] : 

        botchoice = random.choice(["rock" , "paper" , "scissor"])

        print("\n bot choice is : "  , botchoice)

        if userchoice==botchoice :
            print("Draw")
        elif (userchoice=="rock" and botchoice=="scissor" )  or (userchoice=="scissor" and botchoice=="paper") or (userchoice=="paper" and botchoice=="rock") :
            print("you win your point increased by 1")
            userpoints+=1    

        else :
            print("Bot wins bot point increased by 1")
            botpoints+=1    
    else :
        print("Invalid choice ")
    

print("\n Yout points is : " , userpoints)
print("Bot points is : " , botpoints , "\n")



if botpoints==userpoints :
    print("Draw")
elif botpoints>userpoints :
    print("Bot win")
else  :
    print("You win ")        




