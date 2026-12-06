N = 1024*768
i = 12
Sp = 1310720
for n in range (1,1000):
    V = N*i
    Vp = V * n
    if Vp/Sp <= 300:
        print(f'n = {n}')