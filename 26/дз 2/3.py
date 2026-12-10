f = open('26_3(1).txt').readlines()
N, M = map(int, f[0].split())
dlins = []
for i in range(M):
    m = f[i + 1].split()
    dlins.append(int(m[1]))
dlins.sort(reverse=True)
podarok = [dlins[0]]
for i in dlins[1:]:
    if podarok[-1] - i >= 5 and podarok[-1] % 2 != i % 2:
        podarok.append(i)
print(len(podarok))
print(podarok[-1])