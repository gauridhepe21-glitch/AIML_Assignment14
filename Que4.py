import numpy as np
data = np.arange(1, 25)
a = data.reshape(4, 6)
b = data.reshape(3, 8)
c = data.reshape(2, 3, 4)

print(a, a.shape)
print(b, b.shape)
print(c, c.shape)
