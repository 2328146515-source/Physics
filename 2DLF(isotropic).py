import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import levy_stable

t_max = 1000
x, y = 0, 0
x_path, y_path = [x], [y]

alpha = 1.9
scale = 1.0

for t in range(1, t_max):
    # 1. Generate random angles (isotropic)
    theta = np.random.uniform(0, 2 * np.pi)

    # 2. Generate random lengths (1D L'evy Flight)
    step_length = levy_stable.rvs(alpha=alpha, beta=0, loc=0, scale=scale)

    # 3. Coordinate components
    dx = step_length * np.cos(theta)
    dy = step_length * np.sin(theta)

    x += dx
    y += dy
    x_path.append(x)
    y_path.append(y)

plt.figure(figsize=(8, 8))
plt.plot(x_path, y_path, lw=0.5, c='darkgreen')
plt.scatter(0, 0, c='red', label='Start')
plt.title(f"Isotropic 2D Lévy Flight (alpha={alpha})")
plt.axis('equal')
plt.show()