import io
import numpy as np
from PIL import Image

s = 4  # scale factor
rng = np.random.default_rng(0)


def gaussian(sigma=1.6, size=7):
    t = np.arange(size) - size // 2
    k = np.exp(-t**2 / (2 * sigma**2))
    return k / k.sum()


def blur(x, k):
    """Filter along rows, then columns."""
    r = len(k) // 2
    pad = ((r, r), (r, r), (0, 0))
    p = np.pad(x, pad, mode="edge")
    h, w = x.shape[:2]
    p = sum(c * p[:, i:i + w]
            for i, c in enumerate(k))
    return sum(c * p[i:i + h]
               for i, c in enumerate(k))


def decimate(x):
    """Keep one pixel per s x s block."""
    return x[s // 2::s, s // 2::s]


def noise(x, sigma=30):
    return x + rng.normal(0, sigma, x.shape)


def to_uint8(x):
    x = np.clip(np.round(x), 0, 255)
    return x.astype(np.uint8)


def jpeg(x, quality=50):
    buf = io.BytesIO()
    img = Image.fromarray(to_uint8(x))
    img.save(buf, "JPEG", quality=quality)
    return np.asarray(Image.open(buf), float)


def psnr(a, b):
    mse = np.mean((a - b) ** 2)
    return 10 * np.log10(255**2 / mse)


img = Image.open("cat-original.png")
x = np.asarray(img, dtype=float)
k = gaussian()

# BD: blur, then keep one pixel per block
bd = decimate(blur(x, k))
# DN: bicubic downsampling, then noise
bic = Image.Resampling.BICUBIC
bi = img.resize((64, 64), bic)
dn = noise(np.asarray(bi, dtype=float))

# The same noise level in two places
after = noise(bd)
before = decimate(blur(noise(x), k))
for name, y in [("after", after),
                ("before", before)]:
    sd = np.std(y - bd)
    print(f"noise {name:6s} blur: {sd:4.1f}")
sd = np.std(to_uint8(after) - bd)
print(f"after, as 8-bit:   {sd:4.1f}")

clean = to_uint8(bd).astype(float)
tests = [("JPEG of clean y", jpeg(bd)),
         ("noisy y", to_uint8(after)),
         ("JPEG of noisy y", jpeg(after))]
for name, y in tests:
    db = psnr(np.asarray(y, float), clean)
    print(f"{name:15s} {db:.2f} dB")

images = {"bd": bd, "dn": dn,
          "after": after, "before": before,
          "jpeg": jpeg(after)}
for name, y in images.items():
    out = Image.fromarray(to_uint8(y))
    out.save(f"cat-{name}.png")
