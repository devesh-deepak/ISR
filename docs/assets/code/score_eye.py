import numpy as np
from PIL import Image
from psnr import psnr

# rows and columns 30-109: left eye
eye = (slice(30, 110), slice(30, 110))
orig = Image.open("cat-original.png")
b = np.asarray(orig)
methods = (
    "nearest",
    "bilinear",
    "bicubic",
)
for method in methods:
    name = f"cat-{method}.png"
    a = np.asarray(Image.open(name))
    score = psnr(a[eye], b[eye])
    print(method, f"{score:.2f} dB")
