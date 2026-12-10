def six(n):
    s = ''
    while n:
        s = str(n % 6) + s
        n //= 6
    return s
mass = []
for n in range(1, 1000):
    r = six(n)
    if r[-1] == '3':
        r = r.replace('2', '*')
        r = r.replace('0', '2')
        r = r.replace('*', '0')
        r = '10' + r
    else:
        r = '3' + r[1:] + '15'
    if int(r, 6) < 1299:
        mass.append([int(r, 6), n])
mass.sort(reverse=True)
print(mass)