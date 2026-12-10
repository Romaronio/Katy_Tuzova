from math import dist
f = open('27_A_4.txt').readlines()
point = []
for s in f:
    s = s.split()
    point.append([float(s[0].replace(',', '.')), float(s[1].replace(',', '.')), s[2]])
clasters = [[], []]
for x, y, z in point:
    if y > x:
        clasters[0].append([x, y, z])
    else:
        clasters[1].append([x, y, z])
centroids = [[], []]
for i in range(len(clasters)):
    min_dist = 10**8
    for x1, y1, z1 in clasters[i]:
        sum_dist = 0
        for x2, y2, z2 in clasters[i]:
            sum_dist += dist([x1, y1], [x2, y2])
        if sum_dist < min_dist:
            min_dist = sum_dist
            centroids[i] = [x1, y1, z1]
min_dist = 10**8
for i in range(len(clasters)):
        for x, y, z in clasters[i]:
            if z[0] == 'K' and z[-2:] == 'VI' and dist(centroids[i][:2], [x, y]) < min_dist and dist(centroids[i][:2], [x, y]) != 0:
                min_dist = dist(centroids[i][:2], [x, y])
print(int(min_dist * 10_000))

print(int((dist(centroids[0][:2], [-1.5, -1.5]) + dist(centroids[1][:2], [-1.5, -1.5])) * 10_000))


# f = open('27_B_4.txt').readlines()
# point = []
# for s in f:
#     s = s.split()
#     point.append([float(s[0].replace(',', '.')), float(s[1].replace(',', '.')), s[2]])
# clasters = [[], [], []]
# for x, y, z in point:
#     if y > x + 1 and y < -x + 13:
#         clasters[0].append([x, y, z])
#     elif y < 7:
#         clasters[1].append([x, y, z])
#     else:
#         clasters[2].append([x, y, z])
# centroids = [[], [], []]
# for i in range(len(clasters)):
#     min_dist = 10**8
#     for x1, y1, z1 in clasters[i]:
#         sum_dist = 0
#         for x2, y2, z2 in clasters[i]:
#             sum_dist += dist([x1, y1], [x2, y2])
#         if sum_dist < min_dist:
#             min_dist = sum_dist
#             centroids[i] = [x1, y1, z1]
# kol = []
# for i in range(len(clasters)):
#     k = 0
#     for x, y, z in clasters[i]:
#         if z[0] == 'K' and z[-2:] == 'VI':
#             k += 1
#     kol.append(k)
#
# print(int(centroids[0][0] * 10_000))
# print(int(centroids[0][1] * 10_000))