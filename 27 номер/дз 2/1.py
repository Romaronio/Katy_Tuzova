from math import dist
from turtle import *

f = open('27_A_1.txt').readlines()
points = [list(map(float, s.replace(',', '.').split())) for s in f]

screensize(5000, 5000)
tracer(0)
k = 20
pu()
for x in range(-40, 40):
    for y in range(-40, 40):
        goto(x * k, y * k)
        dot(3)
for x, y in points:
    goto(x * k, y * k)
    dot(3, 'blue')

clasters = []
while points:
    clasters.append([points.pop()])
    for p1 in clasters[-1]:
        for p2 in points[:]:
            if dist(p1, p2) < 1:
                clasters[-1].append(p2)
                points.remove(p2)

clasters = [i for i in clasters if len(i) > 1]

centroid = [[], []]
for i in range(2):
    min_dist = 10 ** 8
    for x1, y1 in clasters[i]:
        sum_dist = 0
        for x2, y2 in clasters[i]:
            sum_dist += dist([x1, y1], [x2, y2])
        if sum_dist < min_dist:
            min_dist = sum_dist
            centroid[i] = [x1, y1]

goto(centroid[0][0] * k, centroid[0][1] * k)
dot(3, 'red')
goto(centroid[1][0] * k, centroid[1][1] * k)
dot(3, 'red')

Px = min(centroid[0][0], centroid[1][0])
Py = min(centroid[0][1], centroid[1][1])

print(int(abs(Px) * 10_000), int(abs(Py) * 10_000))


# f = open('27_B_1.txt').readlines()
# points = [list(map(float, s.replace(',', '.').split())) for s in f]
#
# screensize(5000, 5000)
# tracer(0)
# k = 20
# pu()
# for x in range(-40, 40):
#     for y in range(-40, 40):
#         goto(x * k, y * k)
#         dot(3)
# for x, y in points:
#     goto(x * k, y * k)
#     dot(3, 'blue')
#
# clasters = []
# while points:
#     clasters.append([points.pop()])
#     for p1 in clasters[-1]:
#         for p2 in points[:]:
#             if dist(p1, p2) < 1:
#                 clasters[-1].append(p2)
#                 points.remove(p2)
#
# clasters = [i for i in clasters if len(i) > 1]
#
# s1max = 0
# s2min = 0
# centroid = [[], [], []]
# for i in range(3):
#     min_dist = 10 ** 8
#     for x1, y1 in clasters[i]:
#         sum_dist = 0
#         for x2, y2 in clasters[i]:
#             sum_dist += dist([x1, y1], [x2, y2])
#         if sum_dist < min_dist:
#             min_dist = sum_dist
#             centroid[i] = [x1, y1]
#             if i == 0:
#                 s1max = sum_dist
#             elif i == 1:
#                 s2min = sum_dist
#
# goto(centroid[0][0] * k, centroid[0][1] * k)
# dot(3, 'red')
# goto(centroid[1][0] * k, centroid[1][1] * k)
# dot(3, 'red')
# goto(centroid[2][0] * k, centroid[2][1] * k)
# dot(3, 'red')
#
# Q1 = s2min / (len(clasters[1]) - 1)
# Q2 = s1max / (len(clasters[0]) - 1)
#
# print(int(abs(Q1) * 10_000), int(abs(Q2) * 10_000))

update()
done()