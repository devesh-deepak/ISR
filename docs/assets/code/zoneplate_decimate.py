import numpy as np
from PIL import Image

hr = Image.open("zoneplate-hr.png")
x = np.asarray(hr, dtype=float)
bicubic = hr.resize(
    (64, 64), Image.Resampling.BICUBIC)

blocks = x.reshape(64, 4, 64, 4)
lr = {
    "every4": x[::4, ::4],
    "box": blocks.mean(axis=(1, 3)),
    "bicubic": np.asarray(bicubic, float),
}

# Beyond 16 LR pixels from the center, the
# rings are too fine for the 64 x 64 grid.
d = np.arange(64) - 31.5
far = np.hypot(d[:, None], d) > 16

for name, y in lr.items():
    out = np.uint8(y.round().clip(0, 255))
    img = Image.fromarray(out)
    img.save(f"zoneplate-{name}.png")
    std = y[far].std()
    print(f"{name:8s} std {std:5.1f}")
