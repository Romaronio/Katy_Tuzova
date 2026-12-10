f = open('26_3(4).txt').readlines()
N = int(f[0])
times = [list(map(int, s.split())) for s in f[1:]]
detailsshlif = times
for i in range(1,N+1):
    detailsshlif[i-1].append(i)
detailsokr = [[i[1], i[0], i[2]] for i in detailsshlif]
shlifovka = [i for i in detailsshlif if i[0] < i[1]]
okrashivanie = [i for i in detailsokr if i[0] < i[1]]
shlifovka.sort()
okrashivanie.sort()
print(shlifovka)
print(okrashivanie)
print(len(shlifovka))