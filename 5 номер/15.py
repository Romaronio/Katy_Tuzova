def five(n):
    s = ''
    while n:
        s = str(n % 5) + s
        n //= 5
    return s
mass = []
for n in range(1, 1000):
    r = five(n)
    sum = r.count('1') + r.count('2') * 2 + r.count('3') * 3 + r.count('4') * 4
    if sum % 5 == 0:
        r = r.replace('1', '*')
        r = r.replace('0', '1')
        r = r.replace('*', '0')
        r += '14'
    else:
        r = '44' + r[2:] + '33'
    if int(r, 5) > 370:
        mass.append([int(r, 5), n])
mass.sort()
print(mass)