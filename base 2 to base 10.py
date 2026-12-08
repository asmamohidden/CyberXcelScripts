def decimal_to_binary(decimal_num):
    return bin(decimal_num)[2:]


def binary_to_decimal(binary_num):
    return int(binary_num, 2)


while True:
    print("\n=== Number Base Converter ===")
    print("1. Decimal to Binary")
    print("2. Binary to Decimal")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        decimal_num = int(input("Enter a decimal number: "))
        binary_result = decimal_to_binary(decimal_num)
        print(f"Binary: {binary_result}")

    elif choice == "2":
        binary_num = input("Enter a binary number: ")
        decimal_result = binary_to_decimal(binary_num)
        print(f"Decimal: {decimal_result}")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")