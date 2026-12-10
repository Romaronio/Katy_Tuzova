from math import dist
# f = open('27_A_6.txt').readlines()
# point = [list(map(float, s.replace(',', '.').split())) for s in f]
# clasters = [[], [], [], []]
# for x, y in point:
#     if x < 2 and y < 0:
#         clasters[0].append([x, y])
#     elif x < 2:
#         clasters[1].append([x, y])
#     elif y < 2:
#         clasters[2].append([x, y])
#     else:
#         clasters[3].append([x, y])
# diametr = [[], [], [], []]
# for i in range(len(clasters)):
#     max_dist = 0
#     for x1, y1 in clasters[i]:
#         for x2, y2 in clasters[i]:
#             if dist([x1, y1], [x2, y2]) > max_dist:
#                 max_dist = dist([x1, y1], [x2, y2])
#     diametr[i] = max_dist
#
# print(int(min(diametr) * 100_000))
# print(int((sum(diametr) / len(diametr)) *100_000))


f = open('27_B_6.txt').readlines()
point = [list(map(float, s.replace(',', '.').split())) for s in f]
clasters = [[], [], [], [], [], [], []]
for x, y in point:
    if x < -4:
        clasters[0].append([x, y])
    elif x < 1 and y > -3:
        clasters[1].append([x, y])
    elif x < 1:
        clasters[2].append([x, y])
    elif x > 6 and y < 0:
        clasters[3].append([x, y])
    elif x > 6:
        clasters[4].append([x, y])
    elif y < 1:
        clasters[5].append([x, y])
    else:
        clasters[6].append([x, y])
diametr = [[], [], [], [], [], [], []]
for i in range(len(clasters)):
    max_dist = 0
    for x1, y1 in clasters[i]:
        for x2, y2 in clasters[i]:
            if dist([x1, y1], [x2, y2]) > max_dist:
                max_dist = dist([x1, y1], [x2, y2])
    diametr[i] = max_dist

print(int(min(diametr) * 100_000))
print(int((sum(diametr) / len(diametr)) *100_000))