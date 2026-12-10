from math import dist
from turtle import *

# f = open('27_A_2.txt').readlines()
# points = [list(map(float, s.replace(',', '.').split())) for s in f]
#
# clasters = []
# while points:
#     clasters.append([points.pop()])
#     for p1 in clasters[-1]:
#         for p2 in points[:]:
#             if dist(p1, p2) < 1:
#                 clasters[-1].append(p2)
#                 points.remove(p2)
# clasters = [i for i in clasters if len(i) > 1]
#
# centroids = [[], []]
# for i in range(2):
#     min_dist = 10 ** 8
#     for p1 in clasters[i]:
#         sum_dist = 0
#         for p2 in clasters[i]:
#             sum_dist += dist(p1, p2)
#         if sum_dist < min_dist:
#             min_dist = sum_dist
#             centroids[i] = p1
#
# Px = max(centroids[0][0], centroids[1][0])
# Py = max(centroids[0][1], centroids[1][1])
#
# print(int(Px * 10_000), int(Py * 10_000))


f = open('27_B_2.txt').readlines()
points = [list(map(float, s.replace(',', '.').split())) for s in f]

clasters = []
while points:
    clasters.append([points.pop()])
    for p1 in clasters[-1]:
        for p2 in points[:]:
            if dist(p1, p2) < 1:
                clasters[-1].append(p2)
                points.remove(p2)
clasters = [i for i in clasters if len(i) > 1]

centroids = [[], [], []]
for i in range(3):
    min_dist = 10 ** 8
    for p1 in clasters[i]:
        sum_dist = 0
        for p2 in clasters[i]:
            sum_dist += dist(p1, p2)
        if sum_dist < min_dist:
            min_dist = sum_dist
            centroids[i] = p1

Q2 = 0
for i in range(3):
    for p1 in clasters[i]:
        if dist(p1, centroids[i]) > Q2:
            Q2 = dist(p1, centroids[i])

Q1 = dist(centroids[1], centroids[2])

print(int(Q1 * 10_000), int(Q2 * 10_000))