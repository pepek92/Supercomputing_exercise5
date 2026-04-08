import os
import random
import numpy as np

folder = r"/projappl/project_2018026/super_data/"
files = [
    file for file in os.listdir(folder)
    if os.path.isfile(os.path.join(folder, file))
]
random_10_files = random.sample(files, 10)
print("Randomly selected files:", random_10_files)

first_row_means = []
for file in random_10_files:
    data = np.load(os.path.join(folder, file))
    first_row = float(data[0].mean())
    first_row_means.append(first_row)

print("Means of the first rows:", first_row_means)
print("Average of the means:", np.mean(first_row_means))