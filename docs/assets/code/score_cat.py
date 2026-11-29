from PIL import Image
from psnr import psnr

original = Image.open("cat-original.png")
methods = ("nearest", "bilinear", "bicubic")
for method in methods:
    name = f"cat-{method}.png"
    score = psnr(Image.open(name), original)
    print(f"{name:16s} {score:.2f} dB")
