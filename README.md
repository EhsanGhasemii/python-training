# Guidline commands

## Python commands
All commands that we needed are available here. 


### 1. How to get input from user? 
```python 
n = input()
```

### 2. How to convert a string to a int? 
```python
inputString = "123"
inputInteger = int(inputString)
```

### 3. Recursive functions in python

```python
def decrementNumbers(n): 

    if (n == 0):
        return
    print(n)
    decrementNumbers(n-1)

def GCD(a, b): 

    a = abs(a)
    b = abs(b)

    
    if (a == b): 
        return a
    
    elif (a > b): 
        return GCD(a - b, b)
    
    elif (b > a): 
        return GCD(b - a, a)

    
```



## Git commands

### 1. How to add not tracked files to the stage? 
```bash
git add .
```

### 2. How to commit current stage? 
```bash
git commit -m "<your_commit>"
```

### 3. How to push your last commit to the hub?
```bash
git push
```

### 4. How to pull the last commits from the hub?
```bash
git pull
```


