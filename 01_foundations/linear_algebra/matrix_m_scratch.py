import time
import numpy as np
def matrix_multiply(A, B):
    row_A = len(A)
    col_A=len(A[0])#looks at the first list and counts number of elements in it
    row_B = len(B)
    col_B = len(B[0])
    if col_A != row_B:
        raise ValueError("Number of columns in A must be equal to number of rows in B")
    result = [[0 for _ in range(col_B)] for _ in range(row_A)]#put 0 in the first row having columns=cols in b and then stacking them in  rows=rows in A
    for i in range(row_A):
       for j in range(col_B):
           for k in range(col_A):
               result[i][j]+=A[i][k]+B[k][j]
    return result
size=100
np.random.seed(42)#to maintain uniformity in the data as diff numbers would give diff time result
A_list=np.random.rand(size,size).tolist()#since np.random.rand creates an np array by default but we want a list of lists thats why .tolist()
B_list=np.random.rand(size,size).tolist()
A_np=np.array(A_list)
B_np=np.array(B_list)

start_time = time.time()
result = matrix_multiply(A_list, B_list)
end_time = time.time()
print(f"Time taken: {end_time - start_time} seconds")

start_time = time.time()
result_np = np.dot(A_np, B_np)
end_time = time.time()
print(f"Time taken with NumPy: {end_time - start_time} seconds")