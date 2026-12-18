import numpy as np

# Requirement 4: Advanced NumPy
data = {
    "name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "age": [25, 30, 35, 40, 45],
    "score": [85.5, 90.0, 78.5, 92.0, 88.5],
}
dtype = [("name", "U20"), ("age", "i4"), ("score", "f8")]
arr = np.array(list(zip(data["name"], data["age"], data["score"])), dtype=dtype)

# c-order is storing matrix as row-major, while fortran-order is storing it as column-major
c_order = np.array(arr, order="C")
fortran_order = np.array(arr, order="F")

print(
    "C-order array:\n", c_order[0][1]
)  # Accessing the second element of the first row
print(
    "Fortran-order array:\n", fortran_order[0][1]
)  # Accessing the second element of the first row

# note I can't see difference in output.

mul2 = np.vectorize(lambda x: x * 2)
result = mul2(arr["age"])
print("Result of vectorized operation:\n", result)

arr3 = arr[np.where(arr["age"] > 30, True, False)]
print("Result of conditional operation:\n", arr3)

arr4 = np.random.rand(1000, 1000)
# normalize arr4 with vectorized operation
normalized_arr4 = (arr4 - np.min(arr4)) / (np.max(arr4) - np.min(arr4))
print("Normalized array:\n", normalized_arr4)
