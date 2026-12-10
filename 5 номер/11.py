def fifteen(n):
    s = ''
    ch = 'abcde'
    while n:
        if n % 15 > 9:
            s = ch[(n % 15) % 10] + s
        else:
            s = str(n % 15) + s
        n //= 15
    return s
a = fifteen(130)
print(a)
print(int(a, 15))

mass = []
for n in range(150, 1000):
    r = hex(n)[2:]
    r = r.replace('a', '1')
    s = 0
    for i in '02468ace':
        s += r.count(i)
    if s > 2:
        r += 'b'
    else:
        r = 'f' + r
    if int(r, 16) > 3500:
        mass.append([int(r, 16), n])
mass.sort()
#print(mass)