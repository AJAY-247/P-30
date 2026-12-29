"""Project 01: A simple command-line calculator."""
def calculate(first: float, operator: str, second: float) -> float:
    if operator == "+": return first + second
    if operator == "-": return first - second
    if operator == "*": return first * second
    if operator == "/":
        if second == 0: raise ZeroDivisionError("Cannot divide by zero.")
        return first / second
    raise ValueError("Choose one of: +, -, *, /")

def main() -> None:
    print("=== P-30 | Project 01: Calculator ===")
    print("Enter q at the operator prompt to quit.")
    while True:
        try:
            first = float(input("\nFirst number: "))
            operator = input("Operator (+, -, *, /): ").strip()
            if operator.lower() == "q":
                print("Goodbye!")
                break
            second = float(input("Second number: "))
            print("Result:", calculate(first, operator, second))
        except ValueError as error:
            print("Input error:", error)
        except ZeroDivisionError as error:
            print("Math error:", error)
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()
