import numpy as np

arr = np.arange(1, 11)

mean = np.mean(arr)
median = np.median(arr)
std = np.std(arr)

print("Mean:", mean)
print("Median:", median)
print("Standard Deviation:", round(std, 3))