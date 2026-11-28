# Graphical representation of the Barnsley Fern using an Iterated Function System (IFS)

import sys
import matplotlib.pyplot as plt
import numpy as np

# 1. Prompt user for n
n = int(input("Enter the number of points (Max 100,000): "))

# Enforce a safe maximum limit of 100,000
MAX_LIMIT = 100000
if n > MAX_LIMIT:
  print(f"\n[Notice] Requested {n} points exceeds the limit.")
  print(f"Automatically capping 'n' to {MAX_LIMIT} for optimal rendering.\n")
  n = MAX_LIMIT
elif n < 1:
  n = 50000

# Pre-allocate array for (x, y) coordinates
points = np.zeros((n, 2))
x, y = 0.0, 0.0

print("Generating Barnsley Fern:")
bar_length = 30

for i in range(n):
  r = np.random.random()

  # Apply the 4 affine transformations based on probability weights
  if r < 0.01:
    # 1. Stem (1% probability)
    next_x = 0.0
    next_y = 0.16 * y
  elif r < 0.86:
    # 2. Successively smaller leaflets (85% probability)
    next_x = 0.85 * x + 0.04 * y
    next_y = -0.04 * x + 0.85 * y + 1.6
  elif r < 0.93:
    # 3. Largest left-hand leaflet (7% probability)
    next_x = 0.20 * x - 0.26 * y
    next_y = 0.23 * x + 0.22 * y + 1.6
  else:
    # 4. Largest right-hand leaflet (7% probability)
    next_x = -0.15 * x + 0.28 * y
    next_y = 0.26 * x + 0.24 * y + 0.44

  x, y = next_x, next_y
  points[i] = [x, y]

  # Terminal progress bar
  if i % max(1, n // 100) == 0 or i == n - 1:
    percent = float(i + 1) / n
    filled_length = int(round(bar_length * percent))
    bar = "=" * max(0, filled_length - 1) + (">" if filled_length > 0 else "")
    spaces = " " * (bar_length - len(bar))
    sys.stdout.write(
        f"\r[{bar}{spaces}] {int(percent * 100)}% ({i + 1}/{n} points)"
    )
    sys.stdout.flush()

print("\n\nDone! Displaying the Barnsley Fern window...")

# 2. Plot the points statically
fig, ax = plt.subplots(figsize=(6, 9))
ax.set_aspect("equal")
ax.axis("off")
ax.set_facecolor("#111111")
fig.patch.set_facecolor("#111111")

# Color by height (y-value) using the 'summer' colormap for a leafy green gradient
ax.scatter(
    points[:, 0],
    points[:, 1],
    s=0.5,
    c=points[:, 1],
    cmap="summer",
    marker=".",
)
ax.set_title(f"Barnsley Fern (n = {n})", color="white", fontsize=14)

plt.show()
