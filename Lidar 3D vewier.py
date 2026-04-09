import numpy as np
import matplotlib.pyplot as plt

# Load data skipping the first 11 lines of the header
# Replace 'pipe_001.pcd' with your actual filename
data = np.loadtxt('000.pcd', skiprows=11)

# Separate the columns into X, Y, and Z
x = data[:, 0]
y = data[:, 1]
z = data[:, 2]


fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

# Plot the points (using 's' for small point size)
ax.scatter(x, y, z, s=1, c=z, cmap='viridis')

ax.set_xlabel('X (Width)')
ax.set_ylabel('Y (Height)')
ax.set_zlabel('Z (Depth)')
plt.show()


import os

all_points = []


# Loop through files pipe_001.pcd to pipe_010.pcd
#for i in range(1, 11):
#    filename = f"pipe_{i:03d}.pcd" # Formats number as 001, 002, etc.
#    if os.path.exists(filename):
#        points = np.loadtxt(filename, skiprows=11)
#        all_points.append(points)

# Combine all files into one big master list
#full_pipe = np.vstack(all_points)
#print(f"Total points loaded: {len(full_pipe)}")
