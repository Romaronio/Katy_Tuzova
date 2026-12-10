def four(n):
    s = ''
    while n:
        s = str(n % 4) + s
        n //= 4
    return s
for n in range(1, 1000):
    r = four(n)
    if len(r) % 2 == 0:
        r = r[:len(r) // 2] + '0' + r[len(r) // 2:]
    if int(r) <= 180:
        print(n, r)