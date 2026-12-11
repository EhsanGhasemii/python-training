# 1) get input from user
n = int(input("Please enter n: "))

# 2) print your input
print("n: ", n)

print(int(n/2))

for i in range(n): 

    # step1) first spaces
    if (i < n / 2): 

        for j in range(i): 
            print(" ", end="")
    
    else: 
        for j in range(n - i - 1): 
            print(" ", end="")

    # step2) print first star
    print("*", end="")

    # step3) second spaces
    if (i < int (n / 2)): 
        for j in range(2 * int (n / 2 - i - 1) + 1):
            print(" ", end="")
        
    elif (i > int (n / 2)): 
        for j in range(2 * int(i - int(n / 2) - 1) + 1): 
            print(" ", end="")

    if (i != int (n / 2)): 
        print("*")
    else: 
        print("")







