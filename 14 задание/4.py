def five(n):
    s = ''
    while n:
        s = str(n % 5) + s
        n //= 5
    return s
n = 1024**789 + 256**678 - 64**567
s = five(n)
print(s.count('4'))