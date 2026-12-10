def GCD(a, b):

    if (a > b):
        return GCD(a-b, b)
    elif (b > a):
        return GCD(b-a, a)
    elif a == b:
        return a

a = int(input())
b = int(input())

result = GCD(a, b)
print (result)