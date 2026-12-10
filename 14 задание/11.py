def seventeen(n):
    k = set()
    while n:
        if (n % 17) % 2 == 0:
            k.add(n % 17)
        n //= 17
    return k
n = 3 * 17**777 + 15 * 17**250 - 6 * 17**100 + 2
print(len(set(seventeen(n))))
print(set(seventeen(n)))