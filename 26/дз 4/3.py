f = open('26_3(2).txt').readlines()
N = int(f[0])
dlins = [int(i) for i in f[1:]]
dlins.sort(reverse=True)
podarok = [dlins[0]]
for i in dlins[1:]:
    if podarok[-1] - i >= 14:
        podarok.append(i)
print(len(podarok))
print(podarok[-1])