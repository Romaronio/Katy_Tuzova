# def f(n):
#     c = 0
#     s = 40**(len(n) - 1)
#     for i in n:
#         c += int(i) * 40**s
#         s //= 40
#     return c

def f(n):
    s = 0
    k = 1
    for i in range(len(str(n))):
        k = 40**i
        s = s + int(str(n)[i]) * k
    return s

print(f(100))
# for x in '0123456789':
#     s = f(f'871{x}291') + f(f'366{x}631') + f(f'973{x}618')
#     if s % 39 == 0:
#         print(x, s/13)