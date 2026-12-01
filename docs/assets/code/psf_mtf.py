import numpy as np

# Offsets -20 to 19 on a 40 x 40 grid
t = np.arange(40) - 20
X, Y = np.meshgrid(t, t)
r2 = X**2 + Y**2

# The image of one bright point is the PSF
gauss = np.exp(-r2 / (2 * 1.6**2))
gauss *= (abs(X) <= 3) & (abs(Y) <= 3)
disk = 1.0 * (r2 <= 3**2)
motion = 1.0 * (Y == 0) * (-5 <= X) * (X < 5)


def show(label, vals):
    row = "".join(f"{v:6.2f}" for v in vals)
    print(f"{label:9s}{row}")


# Row 0 of the 2D FFT holds the frequencies
# along x: entry i is i / 40 cycles per px.
freqs = [0.05, 0.1, 0.2, 0.25]
idx = [round(f * 40) for f in freqs]
show("cycles/px", freqs)
for name, k in [("gaussian", gauss),
                ("disk", disk),
                ("motion", motion)]:
    otf = np.fft.fft2(k / k.sum())
    show(name, abs(otf[0, idx]))
