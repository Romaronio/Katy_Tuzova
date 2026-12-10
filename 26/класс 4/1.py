f = open('26_1.txt').readlines()
N_kol_gruz, M_kol_kont = map(int, f[0].split())
mas_gruz = []
for i in f[1:N_kol_gruz + 1]:
    mas_gruz.append(int(i))
mas_kont = []
for i in f[N_kol_gruz + 1:]:
    mas_kont.append(int(i))
mas_kont.sort()
mas_gruz.sort()
k = 0
mas_gruz_in_cont = []
for i in mas_gruz:
    while len(mas_kont) > k and mas_kont[k] < i:
        k += 1
    if M_kol_kont > k and mas_kont[k] >= i:
        mas_gruz_in_cont.append(i)
        k +=  1
print(len(mas_gruz_in_cont))

best_gruz = 0
for i in mas_gruz[::-1]:
    if i <= mas_kont[-1]:
        best_gruz = i
        break
print(best_gruz - mas_gruz_in_cont[-2])