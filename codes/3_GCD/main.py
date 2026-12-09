

# Function of GCD
def GCD(a, b):
    if (a == 0):
        return 0
    if (b == 0): 
        return 0

    a = abs(a)
    b = abs(b)


    if (a == b): 
        return a

    if (a > b): 
        return GCD(a-b, b)

    elif(b > a): 
        return GCD(b-a, a) 




# Step1) get input from user
a = int(input())
b = int(input())


result = GCD(a, b) # -> GCD(3, 9) -> GCD(3, 6) -> GCD(3, 3) = 3

print(result) 




# Sum(4, 5)











