def GCD(a, b):
    a = abs(a)
    b = abs(b)

    if b == 0:
        return a

    return GCD(b, a % b)


a = int(input())
b = int(input())

print(GCD(a, b))