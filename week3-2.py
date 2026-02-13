#24331A05E3
#2D array
import numpy as np
Ist1 = [[1, 2], [3, 4]]
Ist2 = [[5, 6], [7, 8]]
array=np.array(Ist1)
array1=np.array(Ist2)
print(array.ndim)
print(array1.ndim)
print("addition of two arrays:", np.add(array, array1))
print("size of array:", np.size(array))
print("size of array1:", np.size(array1))
print("shape of array:", np.shape(array))
print("shape of array1:", np.shape(array1))
print("maximum number in Ist1:",np.max(array))
print("minimum number in Ist2:",np.min(array1))
print("multiplication of two arrays:", np.dot(array, array1))
