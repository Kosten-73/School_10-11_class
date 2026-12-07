# # V = 2 * B * F * t
#
# F = 64000
# B = 8 / 8
# t = 2 * 60 + 18
#
# V = (2 * F * B * t) / 1024
# print(V)
#

# t = 3 * 60 + 10
# s = 2
# F = 16 / 8
# B = 12000
#
# V = (2 * F * B * t) / 2**10
# print(f"V = {int(V)}")

# s = 4
# B = 192_000
# F = 16 / 8
#
# V = 967 * 2 ** 20
# t = V / (s * B * F)
#
# print(f"t = {t}")

# V1=35
# s1=1
# s2=2
# F=3.5
# V2=V1/(s1/s2/F)
#
# print(V2)

v = 16000
j = 24
speed = 64000
t = 90

size = 2 * v *  j * t
t2 = size / speed
print(t2)


