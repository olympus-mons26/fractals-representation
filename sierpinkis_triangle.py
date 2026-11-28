# Graphical representation of the Sierpinski Triangle using the Chaos Game algorithm

import sys
import matplotlib.pyplot as plt
import numpy as np

# 1. Prompt user for n
points_to_plot = int(input("Enter the number of points (Max 200,000): "))

# Enforce the maximum limit of 200,000
MAX_LIMIT = 200000
if points_to_plot > MAX_LIMIT:
  print(f"\n[Notice] Requested {points_to_plot} points exceeds the limit.")
  print(f"Automatically capping 'points_to_plot' to {MAX_LIMIT} for optimal rendering.\n")
  points_to_plot = MAX_LIMIT
elif points_to_plot < 1:
  points_to_plot = 1000

# Define the three vertices of the base equilateral triangle
vertices = np.array([[0.0, 0.0], [1.0, 0.0], [0.5, np.sqrt(3) / 2]])

# Pre-calculate points using the Chaos Game algorithm with a progress bar
points = np.zeros((points_to_plot, 2))
current_point = np.array([0.5, 0.5])  # Starting point inside the triangle

print("Generating points:")
bar_length = 30

for i in range(points_to_plot):
  target_vertex = vertices[np.random.randint(0, 3)]
  current_point = (current_point + target_vertex) / 2
  points[i] = current_point

  if i % max(1, points_to_plot // 100) == 0 or i == points_to_plot - 1:
    percent = float(i + 1) / points_to_plot
    filled_length = int(round(bar_length * percent))
    bar = "=" * max(0, filled_length - 1)
    if filled_length > 0:
      bar += ">"
    spaces = " " * (bar_length - len(bar))

    sys.stdout.write(
        f"\r[{bar}{spaces}] {int(percent * 100)}% ({i + 1}/{points_to_plot} points)"
    )
    sys.stdout.flush()

print("\n\nDone! Displaying the fractal window...")

# 2. Plot the points with a color gradient
fig, ax = plt.subplots(figsize=(7, 7))
ax.set_aspect("equal")
ax.axis("off")
ax.set_facecolor("#111111")
fig.patch.set_facecolor("#111111")

# Create an array of numbers from 0 to n to represent the generation order
color_sequence = np.arange(points_to_plot)

# Scatter plot using 'spring' colormap (you can also try 'viridis', 'cool', or 'plasma')
scat = ax.scatter(
    points[:, 0],
    points[:, 1],
    s=1,
    c=color_sequence,
    cmap="spring",
    marker=".",
)

ax.set_title(
    f"Sierpinski Triangle (n = {points_to_plot})",
    color="white",
    fontsize=14,
)

plt.show()
