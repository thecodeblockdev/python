#
# import numpy as np
#
# list = [1,2,3,4,5]
# # Output = 2,4,6,8,10
# print(list * 2)
#
# doubled = [x*2 for x in list]
# print(doubled)
#
# result = []
# for x in list:
#     result.append(x*2)
# print(result)
#
#
# # numpy array/list
#
# np_array = np.array([1, 2, 3, 4, 5])
# # Output = 2,4,6,8,10
# print(np_array * 2)
#
#
# prices = np.array([100, 102, 203, 102])
#
# # 10%
#
# new_price = prices + (prices * 0.1)
# print(new_price)



# Multi-dimensional Numpy Array

import numpy as np

# arry_1d = np.array([1,2,3])
# print(arry_1d)
# print(arry_1d.ndim)
# print(arry_1d.shape)
#
# print(arry_1d[-2])

# array_2d = np.array([[1,2,3], [4,5,6]])
# print(array_2d)
# print(array_2d.ndim)
# print(array_2d.shape)
#
# # 2
# # (2,3)
# print(array_2d[1][2])


# array_3d = np.array([[[1,2,3], [4,5,6]],
#                      [[1,2,3], [4,5,6]],
#                      [[1,2,3], [10,12,45]],])
#
# print(array_3d)
# print(array_3d.ndim)
# print(array_3d.shape)
#
# print(array_3d[0, 1, 2])
# print(array_3d[2,1,2])


x = 10
y = 20
print(f"{x}+{y}={x+y}")

# module.py
def greet():
    print("Hello from module!")



