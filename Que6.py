import numpy as np

mat = np.random.randint(1, 101, (5, 5))
print("Original:\n", mat)

print("Diagonal:", np.diag(mat))
print("Greater than 50:", mat[mat > 50])

mat[mat < 30] = 0
print("Modified:\n", mat)