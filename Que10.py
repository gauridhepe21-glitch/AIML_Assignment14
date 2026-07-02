
import numpy as np
marks = np.random.randint(30, 101, (10, 5))
print("Marks Array:\n", marks)

total = np.sum(marks, axis=1)
avg = np.mean(marks, axis=1)

print("Total Marks:", total)
print("Average Marks:", avg)

print("Highest Scorer Student Index:", np.argmax(total))
print("Lowest Scorer Student Index:", np.argmin(total))

print("Class Mean:", np.mean(marks))
print("Class Std Dev:", np.std(marks))

top3 = np.argsort(total)[-3:]
print("Top 3 Students Marks:\n", marks[top3])