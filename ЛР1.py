import numpy as np
import math
from PIL import Image, ImageOps

img_mat = np.zeros((2000, 2000, 3), dtype=np.uint8)

# for i in range (600):
#     for j in range(800):
#         img_mat[i,j]=[0,0,(i+j)%256]

'''def draw_line_with_step(image, x0, y0, x1, y1, count, color):
    step = 1.0/count
    for t in np.arange (0, 1, step):
        x = round ((1.0 - t)*x0 + t*x1)
        y = round ((1.0 - t)*y0 + t*y1)
        image[y, x] = color'''

'''def draw_line_without_step(image, x0, y0, x1, y1, color):
    count = math.sqrt((x0 - x1) ** 2 + (y0 -y1) ** 2)
    step = 1.0 / count
    for t in np.arange(0, 1, step):
        x = round((1.0 - t) * x0 + t * x1)
        y = round((1.0 - t) * y0 + t * y1)
        image[y, x] = color'''

'''def draw_unknown_line(image, x0, y0, x1, y1, color):

    for x in range(round(x0), round(x1)):
        t = (x-x0)/(x1 - x0)
        y = round ((1.0 - t)*y0 + t*y1)
        image[y, x] = color'''

'''def draw_fix(image, x0, y0, x1, y1, color):
    if (x0 > x1):
        x0, x1 = x1, x0
        y0, y1 = y1, y0

    for x in range(round(x0), round(x1)):
        t = (x-x0)/(x1 - x0)
        y = round ((1.0 - t)*y0 + t*y1)
        image[y, x] = color'''

'''def draw_fix2(image, x0, y0, x1, y1, color):
    xchange = False
    if (abs(x0 - x1) < abs(y0 - y1)):
        x0, y0 = y0, x0
        x1, y1 = y1, x1
        xchange = True

    if (x0 > x1):
        x0, x1 = x1, x0
        y0, y1 = y1, y0

    for x in range(round(x0), round(x1)):
        t = (x-x0)/(x1 - x0)
        y = round ((1.0 - t)*y0 + t*y1)
        if(xchange):
            image[x, y] = color
        else:
            image[y, x] = color'''

'''def draw_without_y(image, x0, y0, x1, y1, color):
    xchange = False
    if (abs(x0 - x1) < abs(y0 - y1)):
        x0, y0 = y0, x0
        x1, y1 = y1, x1
        xchange = True

    if (x0 > x1):
        x0, x1 = x1, x0
        y0, y1 = y1, y0

    y = y0
    dy = abs(y1-y0)/(x1-x0)
    derror = 0.0
    y_update = 1 if y1 > y0 else -1

    for x in range(round(x0), round(x1)):
        if(xchange):
            image[x, round(y)] = color
        else:
            image[round(y), x] = color

        derror += dy
        if (derror > 0.5):
            derror -= 1.0
            y += y_update'''

'''def draw_multiplied(image, x0, y0, x1, y1, color):
    xchange = False
    if (abs(x0 - x1) < abs(y0 - y1)):
        x0, y0 = y0, x0
        x1, y1 = y1, x1
        xchange = True

    if (x0 > x1):
        x0, x1 = x1, x0
        y0, y1 = y1, y0

    y = y0
    dy = 2.0*(x1-x0)*abs(y1-y0)/(x1-x0)
    derror = 0.0
    y_update = 1 if y1 > y0 else -1

    for x in range(round(x0), round(x1)):
        if(xchange):
            image[x, round(y)] = color
        else:
            image[round(y), x] = color

        derror += dy
        if (derror > 2.0*(x1-x0)*0.5):
            derror -= 2.0*(x1-x0)*1.0
            y += y_update'''

def draw_int(image, x0, y0, x1, y1, color):
    xchange = False
    if (abs(x0 - x1) < abs(y0 - y1)):
        x0, y0 = y0, x0
        x1, y1 = y1, x1
        xchange = True

    if (x0 > x1):
        x0, x1 = x1, x0
        y0, y1 = y1, y0

    y = y0
    dy = 2.0*abs(y1-y0)
    derror = 0.0
    y_update = 1 if y1 > y0 else -1

    for x in range(round(x0), round(x1)):
        if(xchange):
            image[x, round(y)] = color
        else:
            image[round(y), x] = color

        derror += dy
        if (derror > (x1-x0)):
            derror -= 2*(x1-x0)
            y += y_update

for k in range(13):
    x0, y0 = 100, 100
    x1 = 100 + 95*math.cos((2 * math.pi * k)/13)
    y1 = 100 + 95*math.sin((2 * math.pi * k)/13)
    # draw_line_with_step(img_mat, x0, y0, x1, y1, 50, 144)  первый вариант
    # draw_line_without_step(img_mat, x0, y0, x1, y1, (136, 0, 255))
    # draw_unknown_line(img_mat, x0, y0, x1, y1, (136, 0, 255))
    # draw_fix(img_mat, x0, y0, x1, y1, (136, 0, 255))
    # draw_fix12(img_mat, x0, y0, x1, y1, (136, 0, 255))
    # draw_without_y(img_mat, x0, y0, x1, y1, (136, 0, 255))
    # draw_multiplied(img_mat, x0, y0, x1, y1, (136, 0, 255))
    # draw_int(img_mat, x0, y0, x1, y1, (136, 0, 255))


# задание 3

file = open('model.obj')
v = []
f = []
for s in file:
    sp = s.split()
    if (sp[0] == 'v'):
        v.append([float(sp[1]), float(sp[2]), float(sp[3])])
    elif(sp[0] == 'f'):
        vs1 = sp[1].split('/')
        vs2 = sp[2].split('/')
        vs3 = sp[3].split('/')
        f.append([float(vs1[0]), float(vs2[0]), float(vs3[0])])

'''for n in v:
    img_mat[round(8000 * n[1])+1000, round(8000 * n[0])+1000] = (136, 0, 255)'''

for k in range(len(f)):
    x0 = v[int(f[k][0])-1][0]*8000 + 1000
    y0 = v[int(f[k][0])-1][1]*8000 + 1000
    x1 = v[int(f[k][1])-1][0]*8000 + 1000
    y1 = v[int(f[k][1])-1][1]*8000 + 1000
    x2 = v[int(f[k][2])-1][0]*8000 + 1000
    y2 = v[int(f[k][2])-1][1]*8000 + 1000

    draw_int(img_mat, x0, y0, x1, y1, (136, 0, 255))
    draw_int(img_mat, x0, y0, x2, y2, (136, 0, 255))
    draw_int(img_mat, x1, y1, x2, y2, (136, 0, 255))


img = Image.fromarray(img_mat)
img = ImageOps.flip(img)
img.save('img.png')