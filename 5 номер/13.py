def four(n):
    s = ''
    while n:
        s = str(n % 4) + s
        n //= 4
    return s
mass = []
for n in range(1, 1000):
    r = four(n)
    if r[0] == '3':
        r = r.replace('3', '*')
        r = r.replace('1', '3')
        r = r.replace('*', '1')
        r = '21' + r
    else:
        r = '1' + r[1:] + '12'
    if int(r, 4) < 598:
        mass.append([int(r, 4), n])
mass.sort(reverse=True)
print(mass)