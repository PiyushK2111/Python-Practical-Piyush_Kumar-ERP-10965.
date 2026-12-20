# Piyush_Kumar_10965_Unit:2_2.2

# Functional Data Pipeline & Recursive Toolkit
total_operations=0

# 1. Fibonacci using recursion
def fibonacci(n):
    global total_operations
    total_operations+=1
    if n<=1:
        return n
    return fibonacci(n-1)+fibonacci(n-2)

# 2. Factorial using recursion
def factorial(n):
    global total_operations
    total_operations+=1
    if n==0 or n==1:
        return 1
    return n*factorial(n-1)

# 3. Recursive list sum
def list_sum(arr,n=None):
    global total_operations
    total_operations+=1
    if n is None:
        n=len(arr)
    if n==0:
        return 0
    return arr[n-1]+list_sum(arr,n-1)

# 4. Recursive binary search
def binary_search(arr, key, low=0, high=None):
    global total_operations
    total_operations+=1
    if high is None:
        high=len(arr)-1
    if low>high:
        return -1
    mid=(low+high)//2
    if arr[mid]==key:
        return mid
    elif key<arr[mid]:
        return binary_search(arr, key, low, mid-1)
    else:
        return binary_search(arr, key, mid+1, high)

# 5. Default and keyword arguments
def student(name, course="Python"):
    print("Name:", name)
    print("Course:", course)


# 6. Local and global scope
def scope_demo():
    global total_operations
    local_value=100
    total_operations+=1
    print("Local variable:", local_value)
    print("Global operations:", total_operations)

# 7. Data transformation pipeline
def data_pipeline():
    global total_operations
    arr=list(map(int, input("Enter numbers: ").split()))

    # Remove negative numbers
    clean=list(filter(lambda x: x >= 0, arr))

    # Extract even numbers
    even=list(filter(lambda x: x % 2 == 0, clean))

    # Apply 10% discount
    discounted=list(map(lambda x: x * 0.90, even))

    # Square the values
    squared=list(map(lambda x: x ** 2, even))

    total_operations+=1
    print("Original List:", arr)
    print("Cleaned List:", clean)
    print("Even Numbers:", even)
    print("Discounted Values:", discounted)
    print("Squared Values:", squared)

while True:
    print("\n===== RECURSIVE TOOLKIT =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Local and Global Scope")
    print("7. Data Pipeline")
    print("8. Total Operations")
    print("9. Exit")
    choice=int(input("Enter choice: "))
    if choice==1:
        n=int(input("Enter n: "))
        for i in range(n):
            print(fibonacci(i), end=" ")
        print()
    elif choice==2:
        n=int(input("Enter number: "))
        print("Factorial:", factorial(n))
    elif choice==3:
        arr=list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(arr))
    elif choice==4:
        arr=list(map(int, input("Enter sorted numbers: ").split()))
        key=int(input("Enter search element: "))
        print("Index:", binary_search(arr, key))
    elif choice==5:
        student("Piyush")
        student(course="Java", name="Rahul")
    elif choice == 6:
        scope_demo()
    elif choice == 7:
        data_pipeline()
    elif choice == 8:
        print("Total Operations:", total_operations)
    elif choice == 9:
        print("Program Ended!")
        break
    else:
        print("Invalid Choice!")
