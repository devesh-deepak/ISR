from PIL import Image

small = Image.open("cat-small.png")
print("input size: ", small.size)
size = (256, 256)

# Bicubic: blend the 4 x 4 nearest pixels
bicubic = small.resize(size, Image.BICUBIC)
bicubic.save("cat-bicubic.png")
print("output size:", bicubic.size)

# Nearest neighbor: copy the closest pixel
nearest = small.resize(size, Image.NEAREST)
nearest.save("cat-nearest.png")
