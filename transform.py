from PIL import Image
import numpy as np
import math

originalImage = Image.open("./jelly.jpg")
originalRaster = originalImage.load()

w = originalImage.width
h = originalImage.height

horizontalTransform = ["horizontalFlip", (w, h), np.array([[-1, 0, w-1],
                                                          [0, 1, 0],
                                                          [0, 0, 1]])]

translate = ["translate", (w, h), np.array([[1, 0, 100],
                                           [0, 1, -200],
                                           [0, 0, 1]])]

scaleUp = ["scaleUp", (w*2, h*2), np.array([[2, 0, 0],
                                            [0, 2, 0],
                                            [0, 0, 1]])]

radians = math.radians(45)

rotationMatrix = np.array([[math.cos(radians), -math.sin(radians), 0],
                           [math.sin(radians), math.cos(radians), 0],
                           [0, 0, 1]])

shiftUpLeft = np.array([[1, 0, -w/2],
                        [0, 1, -h/2],
                        [0, 0, 1]])


shiftDownRight = np.array([[1, 0, w/2],
                           [0, 1, h/2],
                           [0, 0, 1]])


everything = shiftDownRight @ rotationMatrix @ shiftUpLeft


corners = [np.array([0, 0, 1]), np.array([w, 0, 1]), np.array([w, h, 1]), np.array([0, h, 1])]

minx, miny, maxx, maxy = 100000, 10000, -10000, -10000

rotatedCorners = []

for corner in corners:
    rotatedCorners.append(everything @ corner)
    
for rotatedCorner in rotatedCorners:
    if rotatedCorner[0] > maxx: maxx = rotatedCorner[0]
    if rotatedCorner[0] < minx: minx = rotatedCorner[0]
    if rotatedCorner[1] > maxy: maxy = rotatedCorner[0]
    if rotatedCorner[1] < miny: miny = rotatedCorner[0]
    



rotation = ["rotation", (int(maxx - minx), int(maxy-miny)), everything]

transforms = [rotation]

for name, size, matrix in transforms:

    newImage = Image.new("RGB", size)
    newRaster = newImage.load()

    invMatrix = np.linalg.inv(matrix)

    for x in range(newImage.width):
        for y in range(newImage.height):
            # pixel = originalRaster[x,y]

            vector = np.array([x, y, 1])
            result = invMatrix @ vector

            xp = result[0]
            yp = result[1]

            if 0 <= xp < originalImage.width and 0 <= yp < originalImage.height:
                newRaster[x, y] = originalRaster[xp, yp]

    newImage.save(name + ".png")
