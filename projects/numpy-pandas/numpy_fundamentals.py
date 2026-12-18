import numpy as np

# Requirement 2:NumPy Fundamentals

arr1 = np.array(
    [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15], [16, 17, 18, 19, 20]]
)

print(f"arr1:\n{arr1.shape}")
print(f"arr1(1,2):{arr1[1,2]}")
print(f"arr1[1]:{arr1[1]}")
print(f"arr1[-1]:{arr1[-1]}")
print(f"arr1[:,2]:{arr1[:,2]}")

print(f"arr1[arr1 > 10 | arr1 < 3]:{arr1[(arr1 > 10) | (arr1 < 3)]}")

arr2 = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
arr2_reshaped = arr2.reshape(2, 5)
arr2_raveled = arr2_reshaped.ravel()
arr2_reshaped_T = arr2_reshaped.T
arr2_reshaped_flattened = arr2_reshaped.flatten()

print(f"arr2_reshaped:\n{arr2_reshaped}")
print(f"arr2_raveled:\n{arr2_raveled}")
print(f"arr2_reshaped_T:\n{arr2_reshaped_T}")
print(f"arr2_reshaped_flattened:\n{arr2_reshaped_flattened}")

arr3 = np.hstack((arr1, arr2[:4].reshape(4, 1)))
print(f"arr3 hstack:\n{arr3}")

arr4 = np.vstack((arr1, arr2_reshaped))
print(f"arr4 vstack:\n{arr4}")

arr5 = np.concatenate((arr1, arr2[:4].reshape(4, 1)), axis=1)
print(f"arr5 concatenate:\n{arr5}")

arr6 = np.split(arr1, 2)
print(f"arr6 split:\n{arr6}")

arr7 = arr1 + arr1
print(f"arr7 +:\n{arr7}")
arr8 = arr1 * 2
print(f"arr8 * 2:\n{arr8}")
arr9 = arr1 - arr1
print(f"arr9 -:\n{arr9}")
arr10 = arr1 / arr1
print(f"arr10 /:\n{arr10}")


arr9 = arr1 + np.array([1, 1, 1, 1, 1])
print(f"arr9 + broadcasting:\n{arr9}")

print(f"arr1 sum: {np.sum(arr1)}")
print(f"arr1 sum axis=0: {np.sum(arr1, axis=0)}")
print(f"arr1 sum axis=1: {np.sum(arr1, axis=1)}")
print(f"arr1 mean: {np.mean(arr1)}")
print(f"arr1 max: {np.max(arr1)}")
print(f"arr1 min: {np.min(arr1)}")
print(f"arr1 argmin: {np.argmin(arr1)}")
print(f"arr1 argmax: {np.argmax(arr1)}")


print(f"arr1 sqrt: {np.sqrt(arr1)}")
print(f"arr1 exp: {np.exp(arr1)}")
print(f"arr1 log: {np.log(arr1)}")
print(f"arr1 sin: {np.sin(arr1)}")

np.random.seed(0)
arr11 = np.random.randint(1, 100, size=(5, 5))
print(f"arr11:\n{arr11}")
highstsum_row_index = np.argmax(np.sum(arr11, axis=1))
print(
    f"Row with highest sum: {highstsum_row_index}, Sum: {np.sum(arr11[highstsum_row_index])}"
)

cleaned_arr11 = arr11[arr11 > 50]
print(f"Cleaned arr11 (values > 50):\n{cleaned_arr11}")
