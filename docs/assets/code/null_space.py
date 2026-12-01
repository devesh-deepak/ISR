import numpy as np
from PIL import Image
from psnr import psnr

s = 4  # block size and scale factor


def load(name):
    img = Image.open(name).convert("L")
    return np.asarray(img, dtype=float)


def down(x):
    """A: average each s x s block."""
    h, w = x.shape
    b = x.reshape(h // s, s, w // s, s)
    return b.mean(axis=(1, 3))


def up(y):
    """Pseudo-inverse: copy into blocks."""
    return np.kron(y, np.ones((s, s)))


x = load("cat-original.png")
y = down(x)

# Rings minus their own block averages
z = load("zoneplate-hr.png")
rings = z - up(down(z))
# Weaker rings in very dark or bright
# blocks keep every value in 0..255
room = np.minimum(y, 255 - y)
peak = np.abs(rings).max()
gain = np.minimum(0.3, room / peak)

estimates = {
    "blocks": up(y),
    "original": x,
    "rings": up(y) + up(gain) * rings,
}
for name, est in estimates.items():
    gap = np.abs(down(est) - y).max()
    db = psnr(est, x)
    print(f"{name:8s} max |Ax-y| {gap:.0e}",
          f" PSNR {db:5.2f} dB")
    out = np.round(est).astype(np.uint8)
    img = Image.fromarray(out)
    img.save(f"hr-{name}.png")
