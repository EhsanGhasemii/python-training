# step 1) get input from user [t]
t = int(input())

# step2) print input 

# step3) get other inputs 
for i in range(t): 
    q = input().split()

    # step4) convert list of strings to list of integers
    q_int = []
    for item in q: 
        q_int.append(int(item))

    if q_int[0] + q_int[1] + q_int[2] == q_int[3] + q_int[4] + q_int[5]: 
        print("Possible")
    else: 
        print("Impossible")




