from PIL import Image
import numpy as np
import math

originalImage = Image.open("./Tiger.jpg")
originalRaster = originalImage.load()

w = originalImage.width
h = originalImage.height

shiftRight = np.array([[1, 0, w/2],
                       [0, 1, h/2],
                       [0, 0, 1]])

shiftLeft = np.array([[1, 0, -w/2],
                      [0, 1, -h/2],
                      [0, 0, 1]])

transforms = [
    # [np.array([[1,  0,      0],
    #            [0, -1,  h - 1],
    #            [0,  0,      1]]), "verticalFlip", (w, h)],

    # [np.array([[-1,  0,  w - 1],
    #            [0,  1,      0],
    #            [0,  0,      1]]), "horizontalFlip", (w, h)],

    # [np.array([[0, -1, h-1],
    #            [1, 0, 0],
    #            [0, 0, 1]]), "rotate90", (h, w)],

    # [np.array([[0, 1, 0],
    #            [-1, 0, w-1],
    #            [0, 0, 1]]), "rotate-90", (h, w)],

    # [np.array([[.5, 0, 0],
    #            [0, .5, 0],
    #            [0, 0, 1]]), "scaleDown", (w//2, h//2)],

    # [np.array([[2, 0, 0],
    #            [0, 2, 0],
    #            [0, 0, 1]]), "scaleUp", (w*2, h*2)],

    [shiftRight @ np.array([[math.cos(math.radians(45)), -math.sin(math.radians(45)), 0],
               [math.sin(math.radians(45)), math.cos(math.radians(45)), 0],
               [0, 0, 1]]) @ shiftLeft, "rotate45", (w, h)],


    # [np.array([[1, 0, 100],
    #            [0, 1, 100],
    #            [0, 0, 1]]), "translate", (w+100, h+100)],

    # [np.array([[1, 0, -200],
    #            [0, 1, 0],
    #            [0, 0, 1]]), "clip", (min(w,h), min(w, h))]
]

for matrix, matrix_name, size in transforms:
    print(matrix_name)
    finalImage = Image.new("RGB", (size[0], size[1]))
    finalRaster = finalImage.load()

    inverse_matrix = np.linalg.inv(matrix)
    for x in range(finalImage.width):
        for y in range(finalImage.height):
            result = inverse_matrix @ np.array([x, y, 1])

            xp = result[0]
            yp = result[1]

            if 0 <= xp < w and 0 <= yp < h:
                finalRaster[x, y] = originalRaster[xp, yp]

    finalImage.save(f"./{matrix_name}.png")
