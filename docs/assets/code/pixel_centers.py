import numpy as np
from PIL import Image

BILINEAR = Image.Resampling.BILINEAR

# a 1 x 2 image: black, then white
img = Image.fromarray(np.uint8([[0, 255]]))
big = img.resize((4, 1), BILINEAR)
print("Pillow:       ", np.asarray(big)[0])

# input centers at u = 0 and u = 1; s = 2
i = np.arange(4)
rules = {
    "half-pixel:   ": (i + 0.5) / 2 - 0.5,
    "align corners:": i * (2 - 1) / (4 - 1),
    "u = i/s:      ": i / 2,
}
for name, u in rules.items():
    # blend 0 and 255; repeat the edge values
    v = 255 * np.clip(u, 0, 1)
    print(name, np.round(v).astype(int))
