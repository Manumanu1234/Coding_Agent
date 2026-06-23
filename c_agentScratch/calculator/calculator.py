
def calculate(expression):
    parts = []
    current_number = ""
    for char in expression:
        if char.isdigit():
            current_number += char
        else:
            if current_number:
                parts.append(int(current_number))
                current_number = ""
            parts.append(char)
    if current_number:
        parts.append(int(current_number))

    # Simple left-to-right evaluation, ignoring operator precedence
    result = parts[0]
    i = 1
    while i < len(parts) - 1:
        operator = parts[i]
        operand = parts[i+1]
        if operator == '+':
            result += operand
        elif operator == '-':
            result -= operand
        elif operator == '*':
            result *= operand
        elif operator == '/':
            result /= operand
        i += 2
    return result

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        expression = sys.argv[1]
        print(calculate(expression))
    else:
        print("Usage: python calculator.py "expression"")
