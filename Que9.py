import numpy as np

m=np.random.randn(6,6)
print(m)
print("Shape:", m.shape)
print("Size:", m.size)
print("Dtype:", m.dtype)

print("Max Index:", np.argmax(m))
print("Min Index:", np.argmin(m))

print("Top Left 3x3:\n", m[:3, :3])

m[m < 0] = np.abs(m[m < 0])

print("Modified Mean:", np.mean(m))