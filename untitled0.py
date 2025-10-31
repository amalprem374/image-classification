import numpy as np
array1=np.array([[[[2,4,6,7],
                [1,3,4,5],
                [2,7,9,4],
                [4,5,6,9]]]])
array2=np.array([[[[2,4,6,7],
                [1,3,4,8],
                [2,7,9,4],
                [4,1,6,9]]]])
print(array1+array2)
print(array1-array2)
print(array1@array2)
print(array1*array2)