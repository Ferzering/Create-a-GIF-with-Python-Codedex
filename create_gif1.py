import imageio.v3 as iio
filenames = ['shoot_bow1.png', 'shoot_bow2.png']
images = []
for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('shoot_bow.gif', images, duration=2000, loop=0)
