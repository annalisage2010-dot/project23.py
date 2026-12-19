binary_number=int(input("Enter any binary number:"))
def binarytodecimal(bits):
    decimal = 0
    power = 0
    while bits > 0:
        remainder = bits % 10
        decimal = decimal + remainder * (2 ** power)
        bits = bits // 10
        power = power + 1

    return decimal

print("Decimal number:", binarytodecimal(binary_number))