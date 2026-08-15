def Prime_numbers_in_a_range():
    try:
        start_num = int(input("Enter Starting Number : "))
        end_num = int(input("Enter Ending Number : "))

        for i in range(start_num, end_num + 1):
            is_prime = True

            if i < 2:
                is_prime = False

            for divisor in range(2, i):
                if i % divisor == 0:
                    is_prime = False

            if is_prime:
                print(i)

    except ValueError:
        print("Enter Numbers only!")


Prime_numbers_in_a_range()