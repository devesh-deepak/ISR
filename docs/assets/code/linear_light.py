import numpy as np
from PIL import Image

BOX = Image.Resampling.BOX


def to_linear(img):
    """8-bit sRGB values to linear light."""
    v = np.asarray(img) / 255
    low = v / 12.92
    high = ((v + 0.055) / 1.055) ** 2.4
    return np.where(v <= 0.04045, low, high)


def to_srgb(lin):
    """Linear light to 8-bit sRGB values."""
    low = 12.92 * lin
    high = 1.055 * lin ** (1 / 2.4) - 0.055
    v = np.where(lin <= 0.0031308, low, high)
    return np.round(255 * v).astype(np.uint8)


def shrink_linear(img, s):
    """Shrink by s, averaging linear light."""
    a = to_linear(img)
    h, w, *c = a.shape
    a = a.reshape(h // s, s, w // s, s, *c)
    return to_srgb(a.mean(axis=(1, 3)))


# 1-pixel black and white stripes
row = [0, 255, 0, 255]
stripes = Image.fromarray(np.uint8([row] * 4))
a = np.asarray(stripes.resize((2, 2), BOX))
b = shrink_linear(stripes, 2)
print("stripes, stored values:", a[0, 0])
print("stripes, linear light: ", b[0, 0])

cat = Image.open("cat-original.png")
a = np.asarray(cat.resize((64, 64), BOX), int)
b = shrink_linear(cat, 4).astype(int)
d = b - a
print("cat, largest difference:", d.max())
print(f"cat, mean difference: {d.mean():.2f}")
