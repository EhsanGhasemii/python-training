def A(a, b):
    if (a > b):
        return A(a-b, b)
    if (a < b):
        return a

user_input = input().split()

a = int(user_input[0])
b = int(user_input[1])

result = A(a, b)
print (result)