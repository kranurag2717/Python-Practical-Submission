# Name: YOUR NAME | Roll No: YOUR ROLL NUMBER | Unit: 2 | Question: 2.2
operations_count = 0

def track_operation():
    global operations_count
    operations_count += 1

def fibonacci(n):
    track_operation()
    if n <= 1: return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    track_operation()
    if n < 2: return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    track_operation()
    if not values: return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    track_operation()
    if high is None: high = len(values) - 1
    if low > high: return -1
    mid = (low + high) // 2
    if values[mid] == target: return mid
    if target < values[mid]: return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student", message="Welcome"):
    return f"{message}, {name}!"

def main():
    global operations_count
    while True:
        print("\n1 Fibonacci  2 Factorial  3 Recursive list sum/search  4 Data pipeline  5 Scope demo  0 Exit")
        choice = input("Choice: ").strip()
        if choice == "0": break
        try:
            if choice == "1":
                n = int(input("n (0-30): "))
                if not 0 <= n <= 30: raise ValueError("n must be between 0 and 30")
                print("Fibonacci:", fibonacci(n))
            elif choice == "2":
                n = int(input("Non-negative n (0-900): "))
                if not 0 <= n <= 900: raise ValueError("n must be between 0 and 900")
                print("Factorial:", factorial(n))
            elif choice == "3":
                values = list(map(int, input("Enter sorted integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(values))
                target = int(input("Value to search: "))
                print("Index (binary search):", recursive_binary_search(values, target))
            elif choice == "4":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                cleaned = list(filter(lambda x: x >= 0, values))
                evens = list(filter(lambda x: x % 2 == 0, cleaned))
                discounted = list(map(lambda x: round(x * 0.90, 2), cleaned))
                squared = list(map(lambda x: round(x ** 2, 2), evens))
                print("Cleaned:", cleaned, "\nEvens:", evens)
                print("10% discounted:", discounted, "\nEven values squared:", squared)
            elif choice == "5":
                print(greet())
                print(greet(message="Hello", name="Python Learner"))
                print("Operations executed (global scope):", operations_count)
            else:
                print("Invalid choice.")
        except (ValueError, RecursionError) as error:
            print("Input/processing error:", error)
    print("Total recursive operations tracked:", operations_count)

if __name__ == "__main__":
    main()
