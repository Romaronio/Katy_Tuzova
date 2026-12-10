from math import dist
# f = open('27_A_1.txt').readlines()
# point = [list(map(float, i.replace(',', '.').split())) for i in f]
# clasters = [[], []]
# for x, y in point:
#     if y > 10:
#         clasters[0].append([x, y])
#     else:
#         clasters[1].append([x, y])
# anticentroids = [[], []]
# for i in range(len(clasters)):
#     max_dist = 0
#     for x1, y1 in clasters[i]:
#         sum_dist = 0
#         for x2, y2 in clasters[i]:
#             sum_dist += dist([x1, y1], [x2, y2])
#         if sum_dist > max_dist:
#             max_dist = sum_dist
#             anticentroids[i] = [x1, y1]
# print(int((anticentroids[0][0] + anticentroids[0][1]) * 10_000))
# print(int((anticentroids[1][0] + anticentroids[1][1]) * 10_000))

f = open('27_B_1.txt').readlines()
point = [list(map(float, i.replace(',', '.').split())) for i in f]
clasters = []
while point:
    clasters.append([point.pop()])
    for p1 in clasters[-1]:
        for p2 in point[::]:
            if dist(p1, p2) < 1:
                clasters[-1].append(p2)
                point.remove(p2)
clasters = [i for i in clasters if len(i) > 1]
anticentroids = [[], [], []]
for i in range(len(clasters)):
    max_dist = 0
    for x1, y1 in clasters[i]:
        sum_dist = 0
        for x2, y2 in clasters[i]:
            sum_dist += dist([x1, y1], [x2, y2])
        if sum_dist > max_dist:
            max_dist = sum_dist
            anticentroids[i] = [x1, y1]
print(int(anticentroids[2][0] * 10_000))
print(int(anticentroids[1][1] * 10_000))