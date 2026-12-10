from math import ceil
f = open('26_2(2).txt').readlines()
N = int(f[0])
costs = [int(i) for i in f[1:]]
costs.sort()
k = 0
for i in range(len(costs)):
    if costs[i] > 420:
        k = i
        break
bolshe = costs[k:]
menshe = costs[:k]

skidka = [i for i in bolshe[::3]]
skidka02 = [ceil(i * 0.2) for i in bolshe[::3]]
print(sum(costs) - sum(skidka) + sum(skidka02))

k2 = len(bolshe) // 3
print(ceil(sum(bolshe[:k2]) * 0.2) + sum(bolshe[k2:]) + sum(menshe))