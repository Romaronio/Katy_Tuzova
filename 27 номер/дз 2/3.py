from math import dist
f = open('27_A_3.txt').readlines()
point = []
for s in f:
    s = s.split()
    point.append([float(s[0].replace(',','.')), float(s[1].replace(',','.')), s[2]])

clasters = [[], []]
for x, y, z in point:
    if y > x + 1:
        clasters[0].append([x, y, z])
    else:
        clasters[1].append([x, y, z])

bestcentroid = [[], []]
for i in range(len(clasters)):
    min_dist = 10 ** 8
    for x1, y1, z1 in clasters[i]:
        sum_dist = 0
        for x2, y2, z2 in clasters[i]:
            sum_dist += dist([x1, y1], [x2, y2])
        if sum_dist < min_dist:
            min_dist = sum_dist
            bestcentroid[i] = [x1, y1, z1]

min_dist = 10 ** 8
for i in range(len(clasters)):
    for x1, y1, z1 in clasters[i]:
        if z1[0] == 'K' and z1[-3:] == 'III' and dist([x1, y1], bestcentroid[i][:2]) < min_dist:
            min_dist = dist([x1, y1], bestcentroid[i][:2])
print(int(min_dist * 10_000))

A2 = dist(bestcentroid[0][:2], [-1, -2]) + dist(bestcentroid[1][:2], [-1, -2])
print(int(A2 * 10_000))


# f = open('27_B_3.txt').readlines()
# point = []
# for s in f:
#     s = s.split()
#     point.append([float(s[0].replace(',','.')), float(s[1].replace(',','.')), s[2]])
#
# clasters = [[], [], []]
# for x, y, z in point:
#     if y > x and y < -x + 9:
#         clasters[0].append([x, y, z])
#     elif y > 4.1:
#         clasters[1].append([x, y, z])
#     else:
#         clasters[2].append([x, y, z])
#
# bestcentroid = [[], [], []]
# for i in range(len(clasters)):
#     min_dist = 10 ** 8
#     for x1, y1, z1 in clasters[i]:
#         sum_dist = 0
#         for x2, y2, z2 in clasters[i]:
#             sum_dist += dist([x1, y1], [x2, y2])
#         if sum_dist < min_dist:
#             min_dist = sum_dist
#             bestcentroid[i] = [x1, y1, z1]
#
# k = []
# for i in range(len(clasters)):
#     kol = 0
#     for x1, y1, z1 in clasters[i]:
#         if z1[0] == 'K' and z1[-3:] == 'III':
#             kol += 1
#     k.append(kol)
# print(int(bestcentroid[0][0] * 10_000), int(bestcentroid[0][1] * 10_000))