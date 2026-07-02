
import numpy as np
nums=np.random.randint(1,51,20)
print("Array:",nums)
print("Minimum:",np.min(nums),"index",np.argmin(nums))
print("Sum:",np.sum(nums))
print("mean:",np.mean(nums))
print("Std Dev",np.std(nums))