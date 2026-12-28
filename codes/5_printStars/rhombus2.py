n = int(input("please enter n:"))


for i in range (n):
    for j in range(-i + n-1):
        print("-",end="")
    for j in range(2*i + 1):
        print("*",end="")
    for j in range(-1*i + 1*n-1):
        print("-",end="")
    print("")

for i in range (n-1):
    for j in range(i+1):
        print("-",end="")
    for j in range(-2*i + 2*n-3):
        print("*",end="")
    for j in range(i+1):
         print("-",end="")
   
    print("")


