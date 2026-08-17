def bubble_sort(a):
    n = len(a)
    for p in range(n - 1):
        for i in range(n - 1 - p):
            if a[i] > a[i + 1]:
                temp = a[i]
                a[i] = a[i + 1]
                a[i + 1] = temp
                print(f"Swapped: {a[i]} and {a[i + 1]}")
            else:
                print(f"No Swap: {a[i]} and {a[i + 1]}")
            
        print(f"After pass {p + 1}: {a}")

try:
    a = list(map(int, input("Enter the list of numbers separated by spaces: ").split()))
    bubble_sort(a)
except ValueError:
    print("Invalid input. Please enter only numbers separated by spaces.")