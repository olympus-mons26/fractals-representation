# Burning Ship Fractal Generator

import matplotlib.pyplot as plt
import numpy as np

# 1. Prompt user for custom settings
print("--- Burning Ship Fractal Generator ---")
max_iter = int(
    input("Enter max iterations (e.g., 300, higher = sharper details): ")
)
resolution = int(
    input("Enter image resolution width/height (e.g., 1000): ")
)

if max_iter < 10:
  max_iter = 300
if resolution < 200:
  resolution = 1000

# Bounding box for the main Burning Ship view
x1, x2 = -1.8, 0.5
y1, y2 = -2.0, 0.5

# Create coordinate grids
x = np.linspace(x1, x2, resolution)
y = np.linspace(y1, y2, resolution)
c = x + y[:, None] * 1j

z = np.zeros_like(c)
output = np.zeros(c.shape, dtype=int)
m = np.full(c.shape, True, dtype=bool)

print("Calculating Burning Ship escape times...")
for i in range(max_iter):
  # The Burning Ship formula twists the Mandelbrot set by taking absolute values
  z[m] = (np.abs(z[m].real) + 1j * np.abs(z[m].imag)) ** 2 + c[m]
  diverged = np.abs(z) > 4.0
  just_diverged = diverged & m
  output[just_diverged] = i
  m[diverged] = False

  if not np.any(m):
    break

print("Rendering fractal window...")

# 2. Plotting the image
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_aspect("equal")
ax.axis("off")
fig.patch.set_facecolor("#111111")
ax.set_facecolor("#111111")

# Display using the 'inferno' or 'magma' colormap to fit the fiery ship theme
ax.imshow(output, extent=[x1, x2, y1, y2], cmap="inferno", origin="lower")
ax.set_title(
    f"The Burning Ship Fractal (max_iter = {max_iter})",
    color="white",
    fontsize=14,
    pad=15,
)

plt.show()
