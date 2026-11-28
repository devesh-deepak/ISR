import numpy as np
from PIL import Image
from psnr import psnr

small = Image.open("zoneplate-lr.png")
original = Image.open("zoneplate-hr.png")
# the center 64 x 64 region
box = (slice(96, 160), slice(96, 160))

methods = {"NEAREST": Image.NEAREST,
           "BICUBIC": Image.BICUBIC}
for name, method in methods.items():
    big = small.resize((256, 256), method)
    a = np.asarray(big)
    b = np.asarray(original)
    whole = psnr(a, b)
    center = psnr(a[box], b[box])
    print(f"{name:8s} whole  {whole:5.2f} dB")
    print(f"{'':8s} center {center:5.2f} dB")
