from math import dist
# f = open('27_A_5.txt').readlines()
# point = []
# for s in f:
#     s = s.split()
#     point.append([float(s[0].replace(',', '.')), float(s[1].replace(',', '.')), s[2]])
# clasters = [[], []]
# for x, y, z in point:
#     if y > 6:
#         clasters[0].append([x, y, z])
#     else:
#         clasters[1].append([x, y, z])
# centroids = [[], []]
# for i in range(len(clasters)):
#     min_dist = 10**8
#     for x1, y1, z1 in clasters[i]:
#         sum_dist = 0
#         for x2, y2, z2 in clasters[i]:
#             sum_dist += dist([x1, y1], [x2, y2])
#         if sum_dist < min_dist:
#             min_dist = sum_dist
#             centroids[i] = [x1, y1, z1]
# min_dist = 10**8
#
# print(int(dist(centroids[0][:2], centroids[1][:2]) * 10_000))
#
# min_dist = 10**8
# for x1, y1, z1 in clasters[0]:
#     for x2, y2, z2 in clasters[1]:
#         if z2[0] == 'O' and z2[-2:] == 'VI' and z1[0] == 'O' and z1[-2:] == 'VI' and dist([x1, y1], [x2, y2]) < min_dist:
#             min_dist = dist([x1, y1], [x2, y2])
# print(int(min_dist * 10_000))


f = open('27_B_5.txt').readlines()
point = []
for s in f:
    s = s.split()
    point.append([float(s[0].replace(',', '.')), float(s[1].replace(',', '.')), s[2]])
clasters = [[], [], []]
for x, y, z in point:
    if y > 7:
        clasters[0].append([x, y, z])
    elif y < 4:
        clasters[1].append([x, y, z])
    else:
        clasters[2].append([x, y, z])
centroids = [[], [], []]
for i in range(len(clasters)):
    min_dist = 10**8
    for x1, y1, z1 in clasters[i]:
        sum_dist = 0
        for x2, y2, z2 in clasters[i]:
            sum_dist += dist([x1, y1], [x2, y2])
        if sum_dist < min_dist:
            min_dist = sum_dist
            centroids[i] = [x1, y1, z1]

k = 0
for x, y, z in clasters[2]:
    if z[0] == 'O' and z[-2:] == 'VI':
        k += 1
print(k)

k = 0
for x, y, z in clasters[0]:
    if z[0] == 'O' and z[-2:] == 'VI' and dist([x,y], centroids[0][:2]) <= 0.9:
        k += 1
print(k)