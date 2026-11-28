# Graphical representation of the Koch Snowflake using an Iterated Function System (IFS)

import sys
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection

# 1. Prompt user for iterations (Recommended: 1 to 7)
n = int(input("Enter the number of iterations (Max 7): "))

# Enforce a safe limit of 7 for the Koch Snowflake
MAX_LIMIT = 7
if n > MAX_LIMIT:
  print(f"\n[Notice] {n} iterations exceeds the safe limit.")
  print(f"Automatically capping iterations to {MAX_LIMIT} for optimal rendering.\n")
  n = MAX_LIMIT
elif n < 1:
  n = 3


def generate_koch_snowflake(iterations):
  # Initial equilateral triangle vertices (pointing UP)
  h = np.sqrt(3) / 2
  p1 = np.array([0.0, 0.0])
  p2 = np.array([1.0, 0.0])
  p3 = np.array([0.5, h])

  # Store only the edges for the current iteration
  edges = [(p1, p2), (p2, p3), (p3, p1)]

  for step in range(iterations):
    new_edges = []
    total = len(edges)

    for i, (a, b) in enumerate(edges):
      # Progress bar
      percent = (i + 1) / total
      bar_length = 25
      filled = int(round(bar_length * percent))
      bar = "=" * max(0, filled - 1) + (">" if filled > 0 else "")
      spaces = " " * (bar_length - len(bar))
      sys.stdout.write(
          f"\rIteration {step + 1}/{iterations} [{bar}{spaces}]"
          f" {int(percent * 100)}%"
      )
      sys.stdout.flush()

      # Divide segment into thirds: A, C, E, B
      c = a + (b - a) / 3.0
      e = a + 2.0 * (b - a) / 3.0

      # Rotate the middle third by -60 degrees to form an equilateral
      # peak on the exterior of the counterclockwise snowflake boundary.
      middle_third = e - c
      rotation = np.array([
          [0.5, 0.8660254037844386],
          [-0.8660254037844386, 0.5],
      ])
      d = c + rotation @ middle_third

      # Add the 4 new smaller segments
      new_edges.extend([(a, c), (c, d), (d, e), (e, b)])

    print()  # Move to the next line after completing the iteration
    edges = new_edges

  return edges


# Generate the final Koch Snowflake
segments = generate_koch_snowflake(n)
print(f"\nDone! Total segments: {len(segments)}. Displaying window...")

# 2. Plot the final fractal
fig, ax = plt.subplots(figsize=(7, 7))
ax.set_aspect("equal")
ax.axis("off")
ax.set_facecolor("#111111")
fig.patch.set_facecolor("#111111")

lines = [(a, b) for a, b in segments]
ax.add_collection(
    LineCollection(lines, colors="#00BFFF", linewidths=1.0)
)
ax.autoscale_view()

ax.set_title(
    f"Koch Snowflake (n = {n})",
    color="white",
    fontsize=14,
)
plt.show()
