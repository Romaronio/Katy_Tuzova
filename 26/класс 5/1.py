f = open('26_1.txt').readlines()
N = int(f[0])
ryd = [[i] for i in range(100_000)]
for i in f[1:]:
    r, m = map(int, i.strip().split())
    ryd[r].append(m)
res_ryd = []
for i in ryd:
    if len(i) >= 6:
        i.sort()
        res_ryd.append(i)
for j in res_ryd:
    for i in range(len(j) - 5):
        if j[i + 4] - j[i] == 4:
            print(j)
            break