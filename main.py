n = int(input("Enter a decimal number: "))

for _ in range(1):
    if n == 0:
        binary = "0"
    else:
        binary = ""
        temp = n
        while temp > 0:
            remainder = temp % 2
            binary = str(remainder) + binary
            temp = temp // 2

print(binary)