# Graphical representation of the Pythagoras Tree with a spring gradient and dark background

import sys
import matplotlib.pyplot as plt
import numpy as np

# 1. Prompt user for iterations
n = int(input("Enter the number of iterations (Recommended: 8 to 11, Max 12): "))

# Enforce safe limits
MAX_LIMIT = 12
if n > MAX_LIMIT:
  print(f"\n[Notice] {n} iterations exceeds the safe limit.")
  print(f"Automatically capping iterations to {MAX_LIMIT} for smooth rendering.\n")
  n = MAX_LIMIT
elif n < 1:
  n = 8


def draw_pythagoras_tree(ax, p1, p2, depth, max_depth, cmap):
  if depth > max_depth:
    return

  # Vector from p1 to p2 (base of the square)
  v = p2 - p1
  dx, dy = v[0], v[1]

  # Find the other two corners of the square (building upward)
  p3 = p2 + np.array([-dy, dx])
  p4 = p1 + np.array([-dy, dx])

  # Square vertices: p1 -> p2 -> p3 -> p4 -> p1
  square_x = [p1[0], p2[0], p3[0], p4[0], p1[0]]
  square_y = [p1[1], p2[1], p3[1], p4[1], p1[1]]

  # Color styling: Brown for the trunk base, 'spring' gradient for the canopy
  if depth <= 2:
    color = "#8b5a2b"  # Solid wood brown for main trunk layers
  else:
    # Map depth to the 'spring' colormap range
    color_val = (depth - 2) / max(float(max_depth - 2), 1.0)
    color = cmap(color_val)

  ax.fill(square_x, square_y, color=color, edgecolor="#111111", linewidth=0.4)

  # Calculate the peak point for the right-angled triangle on top of the square
  p_top = p4 + 0.5 * (v + np.array([-dy, dx]))

  # Recursively draw left and right branches
  draw_pythagoras_tree(ax, p4, p_top, depth + 1, max_depth, cmap)
  draw_pythagoras_tree(ax, p_top, p3, depth + 1, max_depth, cmap)


# 2. Plotting setup with dark background
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_aspect("equal")
ax.axis("off")
fig.patch.set_facecolor("#111111")
ax.set_facecolor("#111111")

# Initial trunk square base coordinates
base_p1 = np.array([-0.3, 0.0])
base_p2 = np.array([0.3, 0.0])

print(f"Generating enhanced Pythagoras Tree (depth = {n})...")
cmap = plt.get_cmap("spring")
draw_pythagoras_tree(ax, base_p1, base_p2, 1, n, cmap)

ax.set_title(
    f"Pythagoras Tree - Spring Gradient (Depth = {n})",
    color="white",
    fontsize=14,
    pad=15,
)
plt.show()
