def is_kaprekar(num):
    if num == 1:  
        return True
    
    sq = str(num ** 2)
    d = len(str(num))  

    right = int(sq[-d:]) if d <= len(sq) else int(sq)
    left = int(sq[:-d]) if len(sq) > d else 0

    return left + right == num

print("                   Kaprekar Number Checker                  ")
print("------------------------------------------------------------")

try:
    n = int(input("\nEnter a number: "))
    if n < 1:
        print("Please enter a positive integer.")
        exit()
except ValueError:
    print("Invalid input. Please enter a valid integer.")
    exit()

if is_kaprekar(n):
    print(f"\n{n} is a Kaprekar number.")
else:
    print(f"\n{n} is NOT a Kaprekar number.")
