from math import dist
# f = open('27_A_3.txt').readlines()
# point = [list(map(float, s.replace(',', '.').split())) for s in f]
# clasters = [[], []]
# for x, y in point:
#     if x > 4:
#         clasters[0].append([x, y])
#     else:
#         clasters[1].append([x, y])
# medians = [[[], []], [[], []]]
# for i in range(len(clasters)):
#     for x1, y1 in clasters[i]:
#         Bx, Mx, By, My = 0, 0, 0, 0
#         for x2, y2 in clasters[i]:
#             if x2 > x1:
#                 Bx += 1
#             elif x2 < x1:
#                 Mx += 1
#             if y2 > y1:
#                 By += 1
#             elif y2 < y1:
#                 My += 1
#         if Bx == Mx:
#             medians[i][0] = [x1, y1]
#         if By == My:
#             medians[i][1] = [x1, y1]
#
# Px = (medians[0][0][0] + medians[1][0][0]) / 2
# Py = (medians[0][1][1] + medians[1][1][1]) / 2
# print(int(Px * 10_000))
# print(int(Py * 10_000))


f = open('27_B_3.txt').readlines()
point = [list(map(float, s.replace(',', '.').split())) for s in f]
clasters = [[], [], []]
for x, y in point:
    if y < 2:
        clasters[0].append([x, y])
    elif y > 7:
        clasters[1].append([x, y])
    else:
        clasters[2].append([x, y])
medians = [[[], []], [[], []], [[], []]]
for i in range(len(clasters)):
    for x1, y1 in clasters[i]:
        Bx, Mx, By, My = 0, 0, 0, 0
        for x2, y2 in clasters[i]:
            if x2 > x1:
                Bx += 1
            elif x2 < x1:
                Mx += 1
            if y2 > y1:
                By += 1
            elif y2 < y1:
                My += 1
        if Bx == Mx:
            medians[i][0] = [x1, y1]
        if By == My:
            medians[i][1] = [x1, y1]

Px = (medians[0][0][0] + medians[1][0][0] + medians[2][0][0]) / 3
Py = (medians[0][1][1] + medians[1][1][1] + medians[2][1][1]) / 3
print(int(Px * 10_000))
print(int(Py * 10_000))