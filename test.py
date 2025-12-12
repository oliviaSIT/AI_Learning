import numpy as np

a = np.array([1, 3, 5])
b = np.array([2, 4, 6])
print("a * 2 + b: " , a * 2 + b)

A = np.array([[1, 2],
              [3, 4]])

B = np.array([[1, 1],
              [0, 2]])
print("dot: " , A.dot(B))

arr = np.array([10, 20, 30, 40, 50, 60])
print(arr[2:5])