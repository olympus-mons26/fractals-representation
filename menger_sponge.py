# 3D Menger Sponge Generator

import matplotlib.pyplot as plt
import numpy as np

# 1. Prompt user for recursion depth
print("--- 3D Menger Sponge Generator ---")
depth = int(input("Enter recursion depth (Recommended: 2 to 3, Max 4): "))

if depth < 1:
  depth = 2
elif depth > 4:
  print(
      "\n[Notice] Depth > 4 creates over 500,000 voxels and causes severe"
      " lag."
  )
  print("Automatically capping depth to 4 for smooth performance.\n")
  depth = 4

# Grid size scales exponentially by powers of 3
size = 3**depth
print(
    f"Generating a {size}x{size}x{size} Menger Sponge voxel grid (Depth ="
    f" {depth})..."
)

# Initialize a 3D boolean array (True = solid cube present)
sponge = np.ones((size, size, size), dtype=bool)


# Function to recursively carve out the center cross sections
def carve_sponge(arr, d):
  if d == 0:
    return
  s = arr.shape[0] // 3
  for x in range(3):
    for y in range(3):
      for z in range(3):
        # Center blocks of each 3x3x3 subdivision are removed
        # (Where at least two coordinates equal 1 in the 0-1-2 grid)
        if (x == 1) + (y == 1) + (z == 1) >= 2:
          arr[x * s : (x + 1) * s, y * s : (y + 1) * s, z * s : (z + 1) * s] = (
              False
          )
        else:
          sub_block = arr[
              x * s : (x + 1) * s, y * s : (y + 1) * s, z * s : (z + 1) * s
          ]
          carve_sponge(sub_block, d - 1)


carve_sponge(sponge, depth)

print("Rendering 3D interactive window...")

# 2. Plotting with a dark theme and 3D voxel renderer
fig = plt.figure(figsize=(9, 9))
ax = fig.add_subplot(projection="3d")

fig.patch.set_facecolor("#111111")
ax.set_facecolor("#111111")

# Render voxels with clean styling
ax.voxels(sponge, facecolors="#3b82f6", edgecolor="#111111", linewidth=0.1)

ax.set_title(
    f"3D Menger Sponge (Depth = {depth})", color="white", fontsize=14, pad=15
)
ax.axis("off")

plt.show()
