def factorial():
    print("\n" + "=" * 35)
    print("\n          Factorial")
    print("\n" + "=" * 35)

    while True:
        try:
            num = int(input("\nEnter Number: "))

            if num < 0:
                print("Factorial does not exist for negative numbers.")
                continue

            result = 1

            for i in range(1, num + 1):
                result = result * i

            print(f"{num}! = {result}")

            choice = input(
                "\nDo you want a factorial of more numbers? (yes/no/y/n): "
            ).strip().lower()

            if choice not in ["yes", "y"]:
                print("\n" + "=" * 60)
                print("\n   The Program Ended. Thank you for using the program!")
                print("\n" + "=" * 60)
                break

        except ValueError:
            print("Enter a number only!")


factorial()