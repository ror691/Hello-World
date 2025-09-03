#Proyecto final

#pip3 install imageio

import imageio.v3 as iio

filenames = ['team-pic1.png', 'team-pic2.png']
images = []

for filename in filenames:
    images.append(iio.imread(filename))
iio.imwrite('team.gif', images, duration=2.0, loop=0)  # duration is in seconds