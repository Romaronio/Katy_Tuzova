from math import dist
# f = open('27_A_2.txt').readlines()
# point = [list(map(float, i.replace(',', '.').split())) for i in f]
# clasters = []
# while point:
#     clasters.append([point.pop()])
#     for p1 in clasters[-1]:
#         for p2 in point[::]:
#             if dist(p1, p2) < 1:
#                 clasters[-1].append(p2)
#                 point.remove(p2)
# clasters = [i for i in clasters if len(i) > 1]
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
# print(int((max(centroids[0][0], centroids[1][0])) * 10_000))
# print(int((max(centroids[0][1], centroids[1][1])) * 10_000))

f = open('27_B_2.txt').readlines()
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
centroids = [[], [], []]
for i in range(len(clasters)):
    min_dist = 10**8
    for x1, y1 in clasters[i]:
        sum_dist = 0
        for x2, y2 in clasters[i]:
            sum_dist += dist([x1, y1], [x2, y2])
        if sum_dist < min_dist:
            min_dist = sum_dist
            centroids[i] = [x1, y1]
print(int(dist(centroids[1], centroids[2]) * 10_000))
max_dist = 0
for i in range(len(clasters)):
    for x, y in clasters[i]:
        if dist([x, y], centroids[i]) > max_dist:
            max_dist = dist([x, y], centroids[i])
print(int(max_dist * 10_000))