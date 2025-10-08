import imageio.v3 as iio

files = ["hand1.jpg", "hand2.jpg"]

images = [ ]

for file in files:
    images.append(iio.imread(file))

iio.imwrite("hand.gif", images, duration = 0.3, loop = 0)
