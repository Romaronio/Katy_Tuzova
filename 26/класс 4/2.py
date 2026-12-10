from math import ceil
f = open('26_2.txt').readlines()
N = int(f[0])
mas_cost = []
for i in f[1:]:
    mas_cost.append(int(i))
mas_cost.sort()
g = 0
for i in range(len(mas_cost)):
    if mas_cost[i] > 350:
        g = i
        break
bolshe = mas_cost[g:]
menshe = mas_cost[:g]
k = len(bolshe) // 3
print(ceil(sum(mas_cost) - sum(bolshe[:k]) * 0.75))
