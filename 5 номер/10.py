def four(n):
    s = ''
    while n:
        s = str(n % 4) + s
        n //= 4
    return s
mass = []
for n in range(1, 1000):
    r = four(n)
    r = str(n % 2) + r + str(n % 3)
    if int(r, 4) <= 99:
        mass.append(int(r, 4))
print(max(mass))