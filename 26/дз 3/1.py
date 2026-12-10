from math import ceil
f = open('26.1.txt').readlines()
N = int(f[0])
costs = [int(i) for i in f[1:]]
costs.sort()
k = 0
for i in range(len(costs)):
    if costs[i] > 120:
        k = i
        break
bolshe = costs[k:]
menshe = costs[:k]
k2 = len(bolshe) // 2
print(ceil(sum(bolshe[:k2]) * 0.75) + sum(bolshe[k2:]) + sum(menshe))
print(bolshe[k2 - 1])