arithmetic = input("Enter calculation in this format (a , b , operator): ")
arithmeticCalc = ["+", "//", "*"]

parts = [part.strip() for part in arithmetic.split(",")]

if len(parts) != 3:
    print("Invalid input format. Expected format: a , b , operator")
else:
    try:
        a = int(parts[0])
        b = int(parts[1])
        op = parts[2]
        
        if op not in arithmeticCalc:
            print("Unsupported operator. Use one of: +, *, //")
        else:
            if op == "+":
                result = a + b
            elif op == "*":
                result = a * b
            elif op == "//":
                if b == 0:
                    result = "Cannot divide by zero"
                else:
                    result = a // b
        print(f"Result: {a} {op} {b} = {result}")

    except ValueError:
        print("Invalid numbers. Please enter integers for a and b.")
