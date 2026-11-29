# Representation of the Dragon Curve

import matplotlib.pyplot as plt
import numpy as np

# 1. Prompt user for iterations
print("--- Dragon Curve Generator ---")
n = int(input("Enter iterations (Recommended: 10 to 14, Max 16): "))

if n < 1:
  n = 12
elif n > 16:
  print(
      "\n[Notice] > 16 iterations generates over 65,000 segments and can slow"
      " down rendering."
  )
  print("Automatically capping iterations to 16 for smooth performance.\n")
  n = 16

print(f"Generating Dragon Curve at depth {n}...")

# 2. Generate Dragon Curve using complex number folding
z = np.array([0, 1], dtype=complex)
for _ in range(n):
  # Reflect and rotate the reverse of the path by 90 degrees around the endpoint
  z = np.concatenate([z, z[-1] + (z[-1] - z[-2::-1]) * 1j])

print("Rendering fractal window...")

# 3. Plotting with a dark theme and glowing color gradient
fig, ax = plt.subplots(figsize=(9, 9))
ax.set_aspect("equal")
ax.axis("off")
fig.patch.set_facecolor("#111111")
ax.set_facecolor("#111111")

# Plot line segments colored progressively using the 'spring' colormap
segments = len(z) - 1
for i in range(segments):
  # Map segment index to colormap progress
  color_val = i / segments
  color = plt.get_cmap("spring")(color_val)

  ax.plot(
      [z[i].real, z[i + 1].real],
      [z[i].imag, z[i + 1].imag],
      color=color,
      linewidth=max(0.6, 2.0 - (n / 10.0)),
  )

ax.set_title(
    f"Dragon Curve (Iterations = {n})", color="white", fontsize=14, pad=15
)
plt.show()
