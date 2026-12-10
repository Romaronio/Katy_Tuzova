f = open('26_4.txt').readlines()
M, N = map(int, f[0].split())
diametrs = [int(i) for i in f[1:]]
diametrs.sort()
trub = [[diametrs[0]]]
for i in diametrs[1:]:
    if i - trub[-1][-1] <= 4:
        trub[-1].append(i)
    else:
        trub.append([i])
trub = [i for i in trub if len(i) >= N]
print(trub[-1][-N:])
print(trub[-1])