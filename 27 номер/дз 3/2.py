from math import dist
# f = open('27_A_2.txt').readlines()
# point = [list(map(float, s.replace(',', '.').split())) for s in f]
# clasters = [[], []]
# for x, y in point:
#     if y < 2 * x - 0.4:
#         clasters[0].append([x, y])
#     else:
#         clasters[1].append([x, y])
# centroids = [[], []]
# for i in range(len(clasters)):
#     min_dist = 10**8
#     for x1, y1 in clasters[i]:
#         sum_dist = 0
#         for x2, y2 in clasters[i]:
#             sum_dist += dist([x1, y1], [x2, y2])
#         if sum_dist < min_dist:
#             min_dist = sum_dist
#             centroids[i] = [x1, y1]
#
# Px = (centroids[0][0] + centroids[1][0]) / 2
# Py = (centroids[0][1] + centroids[1][1]) / 2
# print(int(Px * 10_000))
# print(int(Py * 10_000))


f = open('27_B_2.txt').readlines()
point = [list(map(float, s.replace(',', '.').split())) for s in f]
clasters = [[], [], [], []]
for x, y in point:
    if y < -2 * x + 24:
        clasters[0].append([x, y])
    elif y < x - 8:
        clasters[1].append([x, y])
    elif y > 3 * x - 26:
        clasters[2].append([x, y])
    else:
        clasters[3].append([x, y])
centroids = [[], [], [], []]
for i in range(len(clasters)):
    min_dist = 10**8
    for x1, y1 in clasters[i]:
        sum_dist = 0
        for x2, y2 in clasters[i]:
            sum_dist += dist([x1, y1], [x2, y2])
        if sum_dist < min_dist:
            min_dist = sum_dist
            centroids[i] = [x1, y1]

Px = (centroids[0][0] + centroids[1][0] + centroids[2][0] + centroids[3][0]) / 4
Py = (centroids[0][1] + centroids[1][1] + centroids[2][1] + centroids[3][1]) / 4
print(int(Px * 10_000))
print(int(Py * 10_000))