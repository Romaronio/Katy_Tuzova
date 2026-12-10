for x in '0123456789abcdefghijkl':
    s = int(f'27{x}98876', 22) + int(f'26{x}51', 22) + int(f'711{x}5', 22)
    if s % 21 == 0:
        print(x, s/21)