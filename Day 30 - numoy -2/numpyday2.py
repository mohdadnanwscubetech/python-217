import numpy as np 


# zeroarr = np.zeros((2,2) , dtype=int)

# onesarr = np.ones((3,1) , dtype=int)

# arangearr = np.arange(5 , 11)

# linearr = np.linspace(1,5 , 10)

# print(linearr)

# # print(arangearr.reshape(3,2))


# # print(zeroarr)


# # print(onesarr)


A = np.array([[1,2,3] , [4,5,np.nan]])

C = np.array([[[1,2] , [2,3]] , [[3,4] ,[5,6]]])

B = np.array([3,4])

A[0][0] = 12345


print(np.isnan(A))

# copyarr = np.copy(A)
# viewarr = A.view()



# print("copy" , copyarr)
# print("view" , viewarr)





# print(np.sum(A,axis=1))

# # print(C)

# print(A>3)

# print(np.where(A>3 , A , 0))


# # print(np.mean(A, axis=1))
