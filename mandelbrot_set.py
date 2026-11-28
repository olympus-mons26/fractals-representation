# Graphical representation of the Mandelbrot Set with a white background and vibrant escape-time glow

import matplotlib.pyplot as plt
import numpy as np

# 1. Prompt user for custom settings
print("--- Enhanced Mandelbrot Set Generator ---")
max_iter = int(
    input("Enter max iterations (e.g., 400, higher = sharper details): ")
)
resolution = int(
    input("Enter image resolution width/height (e.g., 1000): ")
)

if max_iter < 10:
  max_iter = 300
if resolution < 200:
  resolution = 1000

# Perfectly centered boundaries for the main Mandelbrot view
x1, x2 = -2.0, 0.6
y1, y2 = -1.3, 1.3

# Create coordinate grids
x = np.linspace(x1, x2, resolution)
y = np.linspace(y1, y2, resolution)
c = x + y[:, None] * 1j

z = np.zeros_like(c)
output = np.zeros(c.shape, dtype=int)
m = np.full(c.shape, True, dtype=bool)

print("Calculating Mandelbrot escape times...")
for i in range(max_iter):
  z[m] = z[m] ** 2 + c[m]
  diverged = np.abs(z) > 2.0
  just_diverged = diverged & m
  output[just_diverged] = i
  m[diverged] = False

  if not np.any(m):
    break

# Mask the interior points so we can color the set distinctly from the background
masked_output = np.ma.masked_where(m, output)

print("Rendering fractal window with a white background...")

# 2. Plotting with a clean white background
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_aspect("equal")
ax.axis("off")

# Set window and plot background to pure white
fig.patch.set_facecolor("white")
ax.set_facecolor("white")

# Render the solid core silhouette for the interior points inside the set
ax.imshow(
    np.where(m, 1, 0),
    extent=[x1, x2, y1, y2],
    cmap="gray_r",
    origin="lower",
)

# Overlay the vibrant escape-time glow using the 'turbo' colormap
ax.imshow(
    masked_output,
    extent=[x1, x2, y1, y2],
    cmap="turbo",
    origin="lower",
    interpolation="bilinear",
)

ax.set_title(
    f"Mandelbrot Set - White Background (max_iter = {max_iter})",
    color="#111111",
    fontsize=14,
    pad=15,
)

plt.show()
