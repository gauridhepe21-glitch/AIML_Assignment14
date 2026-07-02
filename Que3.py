import numpy as np
arr = np.random.randint(20, 81, (4, 5))

print(arr)
print("Min:", np.min(arr))
print("Max:", np.max(arr))
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Std:", np.std(arr))

print("Row Sum:", np.sum(arr, axis=1))
print("Column Sum:", np.sum(arr, axis=0))
