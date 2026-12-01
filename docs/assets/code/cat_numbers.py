import numpy as np
from PIL import Image

img = Image.open("cat-original.png")
x = np.asarray(img)
print("size:", img.size)
print("shape:", x.shape, x.dtype)
print("range:", x.min(), "to", x.max())
print("nose pixel:", x[190, 150])

# BT.601: one row each for Y', Cb, and Cr
M = np.array([[0.299, 0.587, 0.114],
              [-0.168736, -0.331264, 0.5],
              [0.5, -0.418688, -0.081312]])
c = np.array([0, 128, 128])
ycc = np.round(x @ M.T + c)  # 8-bit values
nose = ycc[190, 150].astype(int)
print("nose Y'CbCr:", nose)

back = (ycc - c) @ np.linalg.inv(M).T
err = np.abs(np.round(back) - x).astype(int)
share = (err > 0).mean()
print("round trip, max error:", err.max())
print(f"values changed: {share:.2%}")
