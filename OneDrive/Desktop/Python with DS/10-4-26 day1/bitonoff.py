num, pos = 10, 1
res = 'on' if num & 1 << pos else 'off'
print(f'{pos} bit on num {num} is {res}')