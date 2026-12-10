def five(n):
    s = ''
    while n:
        s = str(n % 5) + s
        n //= 5
    return s
for x in range(80):
    for y in range(80):
        n = 5**50 + 5**30 - 5**x - y - 5**y - x
        if n < 0:
            print(n)
            print(x, y)
        # s = five(n)
        # print(n, s)
        # if  s.count('0') == 10:
        #     print(x * y)