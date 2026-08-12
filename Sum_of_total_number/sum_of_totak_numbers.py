def sum_of_total_numbers():
    print("\n" + "=" * 35)
    print("\n     Sum of Numbers")
    print("\n" + "=" * 35)

    total = 0

    try:
        number_of_inputs = int(input("\nHow many numbers do you want to add? "))

        for i in range(number_of_inputs):
            number = int(input("Enter number: "))
            total = total + number

        print("\nTotal =", total)

        print("\n" + "=" * 35)
        print("\n   The Program Ended!")
        print("\n" + "=" * 35)

    except ValueError:
        print("\nPlease enter numbers only.")


sum_of_total_numbers()