f = open('26_1_дз.txt').readlines()
n, m = map(int, f[0].split())
gruz = [int(i) for i in f[1:n+1]]
kont = [int(i) for i in f[-m:]]
gruz.sort()
kont.sort()
polog = []
k = 0
for i in kont:
    if k < n:
        if gruz[k] <= i:
            polog.append(gruz[k])
            k += 1
    else:
        break
print(len(polog))
print(polog[-1] - polog[-2])