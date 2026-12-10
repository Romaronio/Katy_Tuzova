def six(n):
    s = ''
    while n:
        s = str(n % 6) + s
        n //= 6
    return s
n = 1296**625 * 216**125 + 36**25 - 6**5
s = six(n)
print(s.count('5'))