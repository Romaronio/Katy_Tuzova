from math import dist
f = open('27_A_3.txt').readlines()
point = []
for s in f:
    s = s.split()
    point.append([float(s[0].replace(',', '.')), float(s[1].replace(',', '.')), s[2]])
print(point)

clasters = [[], []]
for x, y, z in point:
    if y > 15:
        clasters[0].append([x, y, z])
    else:
        clasters[1].append([x, y, z])

bestcentroid = [[], []]
for i in range(len(clasters)):
    min_dist = 10 ** 8
    for x1, y1, z1 in clasters[i]:
        for x2, y2, z2 in clasters[i]:
            sum_dist = sum([dist([x1, y1], [x2, y2]) for x2, y2, z2 in clasters[i]])
        if sum_dist < min_dist:
            min_dist = sum_dist
            bestcentroid[i] = [x1, y1, z1]

print(len(clasters[0]), len(clasters[1]))
print(bestcentroid)

k = 0

for x2, y2, z2 in clasters[1]:
    print(z2)
    if z2[0] + z2[-3:] == 'MIII' and dist(bestcentroid[1][:-1], [x2, y2]) < 1:
        k += 1
print(k)

print(int(dist(bestcentroid[0][:-1],bestcentroid[1][:-1]) * 10_000))