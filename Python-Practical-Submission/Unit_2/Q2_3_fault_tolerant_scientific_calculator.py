# Name: YOUR NAME | Roll No: YOUR ROLL NUMBER | Unit: 2 | Question: 2.3
import math

class NegativeSqrtError(Exception):
    """Raised when a real square root of a negative number is requested."""

history = []

def calculate(operation, value, second=None):
    if operation == "add": return value + second
    if operation == "subtract": return value - second
    if operation == "multiply": return value * second
    if operation == "divide": return value / second
    if operation == "power": return value ** second
    if operation == "sqrt":
        if value < 0: raise NegativeSqrtError("Cannot calculate real square root of a negative number.")
        return math.sqrt(value)
    if operation == "log": return math.log(value)
    if operation == "sin": return math.sin(math.radians(value))
    if operation == "cos": return math.cos(math.radians(value))
    if operation == "tan": return math.tan(math.radians(value))
    raise ValueError("Unknown operation.")

def main():
    print("Scientific Calculator (trigonometric input is in degrees)")
    operations = ["add", "subtract", "multiply", "divide", "power", "sqrt", "log", "sin", "cos", "tan"]
    while True:
        print("\nOperations:", ", ".join(operations), "| history | exit")
        op = input("Operation: ").strip().lower()
        if op == "exit": break
        if op == "history":
            for item in history: print(item)
            continue
        status = "FAILED"
        try:
            if op not in operations: raise ValueError("Choose a listed operation.")
            a = float(input("First number: "))
            b = float(input("Second number: ")) if op in {"add", "subtract", "multiply", "divide", "power"} else None
            result = calculate(op, a, b)
            if isinstance(result, complex) or not math.isfinite(result):
                raise OverflowError("Result is outside the supported real-number range.")
            print("Result:", result)
            history.append(f"{op}({a}, {b}) = {result}")
            status = "SUCCESS"
        except ValueError as error:
            print("Value error:", error)
        except ZeroDivisionError:
            print("Error: division by zero is not allowed.")
        except OverflowError as error:
            print("Overflow error:", error)
        except NegativeSqrtError as error:
            print("Calculation error:", error)
        finally:
            print("Audit status:", status)
    print("\nValid calculation history:")
    for item in history: print(item)

if __name__ == "__main__":
    main()
