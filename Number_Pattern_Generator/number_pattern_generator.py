
def number_pattern_generator():
    print("\n========================  Number Pattern Generator ======================== \n")

    while True:
        print("\n1. Increasing Pattern")
        print("2. Repeated Pattern")
        print("3. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid menu number.")
            continue

        if choice == 1:
            try:
                number = int(input("\nEnter Number: "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            if number <= 0:
                print("Please enter a positive number.")
                continue

            print("\nIncreasing Pattern:")
            pattern = "" 
            for i in range(1,number + 1):
                pattern += str(i)
                print(pattern)
        elif choice == 2:
            try:
                 number = int(input("\nEnter Number: "))

            except ValueError:
                print("Please enter a valid number.")
                continue

            if number <= 0:
                print("Please enter a positive number.")
                continue

            print("\nRepeated Pattern:")
            for i in range(1,number + 1):
                print(str(i) * i)  # we write str(i) * i to repeat the string number, if it is actual real number then it prints the calculate of the number.



        elif choice == 3:
            print("\n========================  Exiting the program ========================")
            break

number_pattern_generator()
