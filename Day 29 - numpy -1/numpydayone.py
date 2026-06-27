import numpy as np 

oned = np.array([1,2,4,5,6,2,3,4] ,dtype=int)

twod = np.array([[1,2] , [2,3]])

threed = np.array([[[1,2] , [2,3]] , [[3,4] , [4,5]]])

# print(twod[1,1])

# print(oned+5)

# print(np.sqrt(oned))

print(threed.ndim)