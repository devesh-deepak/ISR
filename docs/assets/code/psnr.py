import numpy as np


def psnr(image, reference, peak=255.0):
    """PSNR in dB of two aligned images."""
    a = np.asarray(image, dtype=float)
    b = np.asarray(reference, dtype=float)
    if a.shape != b.shape:
        raise ValueError("sizes differ")
    mse = np.mean((a - b) ** 2)
    if mse == 0:
        return float("inf")
    return 10 * np.log10(peak**2 / mse)
