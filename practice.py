a = 2
b = 3
c = "abc"
print(a, b, c)
print(a, b, c, sep=",")
a += 2
a == 5
print(a)
print(c*(a-b))
d = c.find("b")
print(d)
print(d and b)
print(d == True)
e = str(a) + str(b) + str(c) + str(d)
print(e)
print(e[1::2])
print(e+e[::-1])

# Prints the following #
# 2 3 abc
# 2,3,abc
# 4
# abc
# 1
# 3
# True
# 43abc1
# 3b1
# 43abc11cba34



