f = open('26_2.txt').readlines()
S, N = map(int, f[0].split())
polsovately = [int(i) for i in f[1:]]
polsovately.sort()
arhiv = []
for i in polsovately:
    if sum(arhiv) + i <= S:
        arhiv.append(i)
    else:
        break
for i in polsovately[::-1]:
    if sum(arhiv[:-1]) + i <= S:
        print(sum(arhiv[:-1]) + i)
        a = polsovately.index(i)
        break
k = 0
for i in polsovately[::-1]:
    if sum(arhiv[:-1]) + i > S:
        k += 1
print(k)