f = open('26_1(1).txt').readlines()
N = int(f[0])
diametrs = [int(i) for i in f[1:]]
diametrs.sort(reverse=True)
tort = [diametrs[0]]
for i in diametrs[1:]:
    if tort[-1] - i >= 4:
        tort.append(i)
print(len(tort))
print(tort[-1])