def my_range( start , end=None,  skip=1) :

    if end==None :
        end = start
        start=0

    while start < end :
        yield start
        start+=skip


li = list(my_range(1,10))       

print(li)