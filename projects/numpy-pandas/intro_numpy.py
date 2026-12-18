import numpy as np
import time
import json

# Rq 1 :
# Numpy is mathmatical toolbox that help dealing with matrex operations which is the base of current AI revlotion.
# it is different than plain python list in many aspects as it use fixed memory location and c/c++ interaction to optimize the perofromance

print(f"Numpy version :{np.__version__}")

list_1d = [1, 2, 3, 4, 5]
list_2d = [[2, 3, 4, 5, 6], [7, 8, 9, 10, 50]]

arr_1d = np.array(list_1d)
arr_2d = np.array(list_2d)
arr_3d = np.random.randint(0, 10, [3, 2, 3])
arr_zeros = np.zeros((5, 3))
arr_ones = np.ones((5, 3))
arr_arange = np.arange(0, 5, 1)
arr_linespace = np.linspace(0, 1, 5)
arr_eye = np.eye(5)

print(f"arr_1d: {arr_1d}")
print(f"arr_2d: {arr_2d}")
print(f"arr_3d : {arr_3d}")
print(f"arr_zeros : {arr_zeros}")
print(f"arr_ones : {arr_ones}")
print(f"arr_arange : {arr_arange}")
print(f"arr_linespace : {arr_linespace}")
print(f"arr_eye : {arr_eye}")

print(f"arr_eye.shape : {arr_eye.shape}")
print(f"arr_eye.ndim : {arr_eye.ndim}")
print(f"arr_eye.dtype : {arr_eye.dtype}")
print(f"arr_eye.size : {arr_eye.size}")
print(f"arr_eye.itemsize : {arr_eye.itemsize}")


arr_million_num = np.random.randint(0, 10, int(1e7))

starttime = time.time()
loopsum = 0
for i in arr_million_num:
    loopsum += i
print(f"loop sum take: {time.time() - starttime}")

starttime = time.time()
npsum = arr_million_num.sum()
print(f"numpy sum take: {time.time() - starttime}")

# vectorisation is using Numpy methods to perform math operations like sum,mean and ..
# numpy using c/c++ to optimize the performance which make the result faster than regular loops
