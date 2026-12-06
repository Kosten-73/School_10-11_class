print("x y z w  F1 F2")
for x in range(2):
    for y in range(2):
        for z in range(2):
            for w in range(2):
                f1 = int((x == y) and (not w or z))
                f2 = int((not (not x or y)) or (z == w))
                print(x, y, z, w, " ", f1, f2)