
import json 

data = [
    {
        "name" : "adnan" ,
        "rollno" : 23
    }
]


with open("data/students.json" , "w") as file :

    json.dump(data , file , indent=3)


with open("data/students.json" , "r") as file :

 data = json.load(file)



data.append({"name" : "mohit" , "rollno" : 23})


with open("data/students.json" , "w") as file :

    json.dump(data , file , indent=3)
