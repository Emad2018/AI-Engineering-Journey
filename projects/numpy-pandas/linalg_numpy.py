import numpy as np

# Requirement 3: Linear Algebra with NumPy
vector1 = np.array([1, 2, 3])
vector2 = np.array([4, 5, 6])

# Compute the dot product of the two vectors
dot_product = np.dot(vector1, vector2)
print(f"Dot product of {vector1} and {vector2}: {dot_product}")

matrix1 = np.array([[1, 2], [3, 4]])
matrix2 = np.array([[5, 6], [7, 8]])

# Compute the matrix product of the two matrices
matrix_product = np.dot(matrix1, matrix2)
print(f"Matrix product of {matrix1} and {matrix2}:\n{matrix_product}")

# Compute the inverse of a matrix
matrix_inverse = np.linalg.inv(matrix1)
print(f"Inverse of matrix {matrix1}:\n{matrix_inverse}")

# Compute the determinant of a matrix
matrix_determinant = np.linalg.det(matrix1)
print(f"Determinant of matrix {matrix1}: {matrix_determinant}")

# Compute the eigenvalues and eigenvectors of a matrix
eigenvalues, eigenvectors = np.linalg.eig(matrix1)
print(f"Eigenvalues of matrix {matrix1}: {eigenvalues}")
print(f"Eigenvectors of matrix {matrix1}:\n{eigenvectors}")

# solve a system of linear equations Ax = b
A = np.array([[3, 1], [1, 2]])
b = np.array([9, 8])
solution = np.linalg.solve(A, b)
print(
    f"Solution of the system of equations Ax = b where A = {A} and b = {b}: {solution}"
)

# Compute the rank of a matrix
matrix_rank = np.linalg.matrix_rank(matrix1)
print(f"Rank of matrix {matrix1}: {matrix_rank}")

# compute the norm of a vector
vector_norm = np.linalg.norm(vector1)
print(f"Norm of vector {vector1}: {vector_norm}")

# Real-world scenario: determine the unit prices of three products from 3 stores

A = np.array([[2, 1, 1], [1, 3, 2], [3, 2, 1]])
b = np.array([12.0, 19.5, 17.5])
product_prices = np.linalg.solve(A, b)
print("Unit prices of products 1, 2, and 3:", product_prices)
