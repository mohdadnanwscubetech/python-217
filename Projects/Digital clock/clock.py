import time
import os

for hr in range(24) :
    for min in range(60) :
        for sec in range(1 , 60) :
         print(f"{hr} : {min} : {sec}")
         time.sleep(1)
         os.system("cls")