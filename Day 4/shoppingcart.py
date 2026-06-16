bill = 0

p1 = int(input("Enter  the price of p1 : "))
p2 = int(input("Enter  the price of p2 : "))
p3 = int(input("Enter  the price of p3 : "))

bill+=p1
bill+=p2
bill+=p3



bill-= bill/10

print("bill after discount " , bill)

bill+=bill *18 /100

print("Bill after gst aplly : " , bill)