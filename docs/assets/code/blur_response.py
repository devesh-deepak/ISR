import numpy as np

# 7 x 7 Gaussian, sigma 1.6, one axis
t = np.arange(7) - 3
k = np.exp(-t**2 / (2 * 1.6**2))
k = k / k.sum()
for f in (0.125, 0.25):
    w = 2 * np.pi * f * t
    keep = np.sum(k * np.cos(w))
    print(f"{f} cycles/pixel:",
          f"keeps {keep:.3f},",
          f"noise x{1 / keep:.1f}")
