from math import dist
f = open('27_A_4.txt').readlines()
point = [list(map(float, s.replace(',', '.').split())) for s in f]
clasters = [[], [], []]
for x, y in point:
    if y < 0 and x < 2:
        clasters[0].append([x, y])
    elif y < 0:
        clasters[1].append([x, y])
    else:
        clasters[2].append([x, y])
kray = [[], [], []]
for i in range(len(clasters)):
    max_dist = 0
    for x1, y1 in clasters[i]:
        sum_dist = 0
        for x2, y2 in clasters[i]:
            sum_dist += dist([x1, y1], [x2, y2])
        if sum_dist > max_dist:
            max_dist = sum_dist
            kray[i] = [x1, y1]

Tx = (kray[2][0] + kray[1][0]) / 2
Ty = (kray[2][1] + kray[1][1]) / 2
print(int(abs(Tx) * 10_000))
print(int(abs(Ty) * 10_000))


# f = open('27_B_4.txt').readlines()
# point = [list(map(float, s.replace(',', '.').split())) for s in f]
# clasters = [[], [], [], [], []]
# for x, y in point:
#     if y < 2 and x < -3:
#         clasters[0].append([x, y])
#     elif y < 2 and x > 0:
#         clasters[1].append([x, y])
#     elif y < 2:
#         clasters[2].append([x, y])
#     elif x < -1:
#         clasters[3].append([x, y])
#     else:
#         clasters[4].append([x, y])
# kray = [[], [], [], [], []]
# for i in range(len(clasters)):
#     max_dist = 0
#     for x1, y1 in clasters[i]:
#         sum_dist = 0
#         for x2, y2 in clasters[i]:
#             sum_dist += dist([x1, y1], [x2, y2])
#         if sum_dist > max_dist:
#             max_dist = sum_dist
#             kray[i] = [x1, y1]
#
# Tx = (kray[0][0] + kray[1][0] + kray[2][0] + kray[4][0]) / 4
# Ty = (kray[0][1] + kray[1][1] + kray[2][1] + kray[4][1]) / 4
# print(int(abs(Tx) * 10_000))
# print(int(abs(Ty) * 10_000))