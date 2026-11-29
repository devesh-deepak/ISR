from PIL import Image

small = Image.open("cat-small.png")
print("input size: ", small.size)
size = tuple(4 * side for side in small.size)
print("output size:", size)

methods = {
    "nearest": Image.Resampling.NEAREST,
    "bilinear": Image.Resampling.BILINEAR,
    "bicubic": Image.Resampling.BICUBIC,
}
for name, method in methods.items():
    big = small.resize(size, method)
    big.save(f"cat-{name}.png")
