mass = []
for n in range(1, 1000):
    s = bin(n)[2:]
    s = s.replace('0','*')
    s = s.replace('1','#')
    s = s.replace('*', '1')
    s = s.replace('#', '0')
    s = '1' + s
    if s.count('1') % 2 == 0:
        s += '0'
    else:
        s += '1'
    if int(s, 2) > 180:
        mass.append(n)
print(mass)