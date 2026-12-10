def seven(n):
    s = ''
    while n:
        s = str(n % 7) + s
        n //= 7
    return s
mass = []
for n in range(1, 1000):
    r = seven(n)
    if r[-1] == '2':
        r = r.replace('3', '*')
        r = r.replace('1', '#')
        r = r.replace('*', '1')
        r = r.replace('#', '3')
        r += '21'
    else:
        r = '1' + r[1:] + '36'
    if int(r, 7) < 744:
        mass.append([int(r, 7), n])
mass.sort(reverse=True)
print(mass)