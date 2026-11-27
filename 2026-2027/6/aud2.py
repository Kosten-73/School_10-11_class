from turtle import *

left(90), pendown(), tracer(0), screensize(20000, 20000)
k = 30


# for _ in range(4):
#     fd(9 * k)
#     lt(180)
#     backward(10 * k)
#     rt(90)
# up()
# backward(7 * k)
# lt(90)
# fd(3 * k)
# rt(90)
# down()
# for _ in range(2):
#     fd(17 * k)
#     lt(90)
#     fd(20 * k)
#     lt(90)
# up()
#
# for x in range(-30, 30):
#     for y in range(-30, 30):
#         setpos(x * k, y * k)
#         dot(4)
#
# exitonclick()

# for _ in range(2):
#     fd(9 * k)
#     right(90)
#     fd(5 * k)
#     right(270)
# bk(18 * k)
# left(90)
# fd(10 * k)
# right(90)
# penup()
# fd(5 * k)
# right(90)
# fd(4 * k)
# left(90)
# pendown()
# for _ in range(4):
#     fd(5 * k)
#     right(90)
pendown()
for _ in range(10):
    fd(7 * k)
    right(120)






up()

for x in range(-30, 30):
    for y in range(-30, 30):
        setpos(x * k, y * k)
        dot(4)

exitonclick()