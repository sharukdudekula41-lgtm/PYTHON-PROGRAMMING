n = 123

total = sum(int(digit) ** len(str(n)) for digit in str(n))

if total == n:
    print("Armstrong number")
else:
    print("Not an Armstrong number")