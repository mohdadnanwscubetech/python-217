num = "ASDFG1234H"
# print(num[:5])

# print(num[5:9])

if len(num)==10 and num[:5].isalpha() and num[:5].isupper() and num[5:9].isdigit() and num[-1].isalpha() and num[-1].isupper() :
    print("Pan verified " )
else :
    print("invalid")    
