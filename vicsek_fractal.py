# Representation of the Vicsek Fractal

import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

# 1. Prompt user for recursion depth
print("--- Vicsek Fractal Generator ---")
depth = int(input("Enter recursion depth (Recommended: 3 to 4, Max 7): "))

if depth < 1:
  depth = 3
elif depth > 7:
  print(
      "\n[Notice] > 7 iterations generates over 15,000 shapes and can cause"
      " rendering lag."
  )
  print("Automatically capping depth to 7 for smooth performance.\n")
  depth = 7

print(f"Generating Vicsek Fractal at depth {depth}...")


def draw_vicsek(ax, x, y, size, depth, max_depth):
  if depth == 0:
    # Color gradient based on depth using the 'inferno' colormap
    color_val = 1.0
    color = plt.get_cmap("inferno")(color_val)
    rect = patches.Rectangle(
        (x, y),
        size,
        size,
        linewidth=0.3,
        edgecolor="#111111",
        facecolor=color,
    )
    ax.add_patch(rect)
    return

  s3 = size / 3.0

  # The 5 squares of the Greek cross (Center + 4 orthogonal directions)
  offsets = [
      (s3, s3),  # Center
      (s3, 2 * s3),  # Top
      (s3, 0),  # Bottom
      (0, s3),  # Left
      (2 * s3, s3),  # Right
  ]

  for dx, dy in offsets:
    if depth == 1:
      # Color gradient mapped by recursion level for higher contrast
      color_val = (max_depth - depth) / max(float(max_depth), 1.0)
      color = plt.get_cmap("spring")(color_val)
      rect = patches.Rectangle(
          (x + dx, y + dy),
          s3,
          s3,
          linewidth=0.3,
          edgecolor="#111111",
          facecolor=color,
      )
      ax.add_patch(rect)
    else:
      draw_vicsek(ax, x + dx, y + dy, s3, depth - 1, max_depth)


# 2. Plotting setup with dark theme
fig, ax = plt.subplots(figsize=(9, 9))
ax.set_aspect("equal")
ax.axis("off")
fig.patch.set_facecolor("#111111")
ax.set_facecolor("#111111")

# Draw the initial root square
draw_vicsek(ax, 0.0, 0.0, 1.0, depth, depth)

# Set axis limits with a slight margin
ax.set_xlim(-0.05, 1.05)
ax.set_ylim(-0.05, 1.05)

ax.set_title(
    f"Vicsek Fractal - Cross Form (Depth = {depth})",
    color="white",
    fontsize=14,
    pad=15,
)
plt.show()
