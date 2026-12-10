def twentyfive(n):
    s = '0123456789abcdefghijklmno'
    r = ''
    while n:
        r = s[n % 25] + r
        n //= 25
    return r
n = 4 * 3125**2019 + 3 * 625**2020 - 2 * 125**2021 + 25**2022 - 4 * 5**2023 - 2024
s = twentyfive(n)
k = 0
for i in 'abcdefghijklmno':
    k += s.count(i)
print(k)