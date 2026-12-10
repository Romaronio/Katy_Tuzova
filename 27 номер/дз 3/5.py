from math import dist
f = open('27_A_5.txt').readlines()
point = [list(map(float, s.replace(',', '.').split())) for s in f]
clasters = [[], [], [], []]
for x, y in point:
    if x < 2 and y < 0:
        clasters[0].append([x, y])
    elif x < 2:
        clasters[1].append([x, y])
    elif y < 2:
        clasters[2].append([x, y])
    else:
        clasters[3].append([x, y])
isolate = [[], [], [], []]
for i in range(len(clasters)):
    min_k = 10**8
    for x1, y1 in clasters[i]:
        k = 0
        for x2, y2 in clasters[i]:
            if dist([x1, y1], [x2, y2]) <= 1:
                k += 1
        if k < min_k:
            min_k = k
            isolate[i] = [x1, y1]
        elif k == min_k:
            if y1 > isolate[i][1]:
                isolate[i] = [x1, y1]

Px = (isolate[0][0] + isolate[1][0] + isolate[2][0] + isolate[3][0]) / 4
Py = (isolate[0][1] + isolate[1][1] + isolate[2][1] + isolate[3][1]) / 4
print(int(abs(Px) * 100_000))
print(int(abs(Py) * 100_000))


# f = open('27_B_5.txt').readlines()
# point = [list(map(float, s.replace(',', '.').split())) for s in f]
# clasters = [[], [], [], [], [], [], []]
# for x, y in point:
#     if x < -4:
#         clasters[0].append([x, y])
#     elif x < 1 and y > -3:
#         clasters[1].append([x, y])
#     elif x < 1:
#         clasters[2].append([x, y])
#     elif x > 6 and y < 0:
#         clasters[3].append([x, y])
#     elif x > 6:
#         clasters[4].append([x, y])
#     elif y < 1:
#         clasters[5].append([x, y])
#     else:
#         clasters[6].append([x, y])
# isolate = [[], [], [], [], [], [], []]
# for i in range(len(clasters)):
#     min_k = 10**8
#     for x1, y1 in clasters[i]:
#         k = 0
#         for x2, y2 in clasters[i]:
#             if dist([x1, y1], [x2, y2]) <= 1:
#                 k += 1
#         if k < min_k:
#             min_k = k
#             isolate[i] = [x1, y1]
#         elif k == min_k:
#             if y1 > isolate[i][1]:
#                 isolate[i] = [x1, y1]
#
# Px = (isolate[0][0] + isolate[1][0] + isolate[2][0] + isolate[3][0] + isolate[4][0] + isolate[5][0] + isolate[6][0]) / 7
# Py = (isolate[0][1] + isolate[1][1] + isolate[2][1] + isolate[3][1] + isolate[4][1] + isolate[5][1] + isolate[6][1]) / 7
# print(int(abs(Px) * 100_000))
# print(int(abs(Py) * 100_000))