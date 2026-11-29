# Graphical representation of the Tetrahedral Sierpinki Gasket / Sierpinski Tertahedron

import matplotlib.pyplot as plt
import numpy as np

# 1. Prompt user for point count
print("--- 3D Sierpinski Tetrahedron Generator ---")
n_points = int(
    input(
        "Enter number of points (Recommended: 100,000 to 200,000, Max 500,000):"
        " "
    )
)

if n_points < 10000:
  n_points = 100000
elif n_points > 500000:
  n_points = 500000

print(f"Calculating {n_points:,} points using the 3D Chaos Game...")

# 2. Define the four vertices of a regular tetrahedron in 3D
vertices = np.array(
    [
        [0.0, 0.0, 0.0],
        [1.0, 0.0, 0.0],
        [0.5, np.sqrt(3) / 2, 0.0],
        [0.5, np.sqrt(3) / 6, np.sqrt(6) / 3],
    ]
)

# Initialize points array
points = np.zeros((n_points, 3))
current = np.array([0.5, 0.3, 0.2])

# Chaos game loop: jump halfway to a randomly chosen vertex
for i in range(n_points):
  v = vertices[np.random.randint(0, 4)]
  current = (current + v) / 2.0
  points[i] = current

print("Rendering 3D interactive window...")

# 3. Plotting in 3D with dark theme and spring gradient
fig = plt.figure(figsize=(9, 9))
ax = fig.add_subplot(projection="3d")

fig.patch.set_facecolor("#111111")
ax.set_facecolor("#111111")

# Scatter plot colored by the Z-axis height using the 'spring' colormap
ax.scatter(
    points[:, 0],
    points[:, 1],
    points[:, 2],
    s=0.6,
    c=points[:, 2],
    cmap="spring",
    edgecolors="none",
)

ax.set_title(
    f"Sierpinski Tetrahedron ({n_points:,} Points)",
    color="white",
    fontsize=14,
    pad=15,
)
ax.axis("off")

plt.show()
