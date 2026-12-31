import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])
print(arr)
print(arr.ndim)
print(arr.shape)
print(arr.dtype)

print("########################################################")

arr1 = np.array([['1', '2', '3'], ['4', '5', '6'], ['7', '8', '9']])
print(arr1.ndim)
print(arr1.shape)
print(arr1.dtype)

print("########################################################")

arr2 = np.array([[[1, 2], [1, 3]], [[1, '4'], [7, 8]]])
print(arr2)
print(arr2.ndim)
print(arr2.shape)
print(arr2.dtype)

print("########################################################")


arr = np.full((3, 4), 7)
print(arr)

print(np.zeros((3, 4)))

print(np.ones((1, 5)))

print(np.ones((2, 2), dtype=int))


fruits = np.array(['kiwi', 'apple', 'orange'])
print(fruits.dtype)
print(fruits)

fruits[2] = 'pineapple'
print(fruits)

print(fruits.itemsize)

fruits = fruits.astype('U20')

fruits[2] = 'pineapple'
print(fruits)

mixed = np.array([200, 'apple'])
print(mixed)
print(mixed.dtype)

arr = np.arange(1, 100, 10)
print(arr)

arr = np.arange(1, 10)
print(arr)

arr = np.array([3, 23, 12, 43, 6])
print(arr[0:len(arr):2])


arr = np.array([[1, 2, 3, 4, 5, 6], [7, 6, 5, 4, 3, 2], [10, 20, 21, 35, 12, 11]])
flattened_arr = arr.flatten()
print(flattened_arr)


#Broadcasting
first_array = np.array([1, 2, 3, 4, 5])
second_array = np.array([3, 4, 5, 6, 7])

print(first_array + second_array)

f_arr = np.array([[2, 3, 4], [1, 2, 3]])
s_arr = np.array([3, 4, 5])

print(f_arr + s_arr)

f_arr = np.array([[3], [1], [2]])
s_arr = np.array([1, 2, 3])

print(f_arr + s_arr)


#Filtering
arr = np.array([[1, 5, 8], [6, 3, 7]])
print(arr)
filtered_arr = arr[arr > 5]
print(filtered_arr)     #array will be flattened

filtered_arr = np.where(arr <= 5, arr, -1)
print(filtered_arr)

concat_arr = np.concatenate((arr, filtered_arr))
print(concat_arr)

arr = np. array([[1, 5, 7], [3, 8, 9]])
print(arr.transpose())

print(arr.reshape(3, 2))

random_arr = np.random.randint(1, 100, size = (3, 4))
print(random_arr)