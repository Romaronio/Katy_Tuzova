f = open('26_3.txt').readlines()
N_korob = int(f[0])
mas_korob = []
for i in f[1:]:
    mas_korob.append(int(i))
mas_korob.sort(reverse=True)
mas_podarok = [mas_korob[0]]
for i in mas_korob[1:]:
    if mas_podarok[-1] - i >= 11:
        mas_podarok.append(i)
print(len(mas_podarok))
print(mas_podarok[-1])