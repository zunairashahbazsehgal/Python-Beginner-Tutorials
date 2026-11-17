print("=" * 24)
print("Ticket Price Calculator")
print("=" * 24)
print()

print("Information about you.")
print()
age = input("Enter your Age (Kid, Toddler, Adult, Senior citizen): ").strip().lower()
seats = input("Enter your seat standard (Normal or VIP): ").strip().lower()

try:
    tickets = int(input("How many tickets do you want? "))
    if tickets <= 0:
        print("Please enter at least 1 ticket!")
        exit()
except ValueError:
    print("Invalid input! Please enter a whole number for tickets.")
    exit()

print()
print("Okay, the process has ended!")
print("For your information, Normal seats are $10 and VIP seats are $30.")

# Logic Part
if seats == "vip":
    print("---------------------------------------------------")
    print()
    print("VIP Seat")
    if age == "kid":
        print("Your Total Ticket price is $", 30 * tickets)
    elif age == "toddler":
        print("Your Total Ticket price is $", 30 * tickets)
    elif age == "senior citizen":
        print("Senior Citizens get a 6% Discount!")
        print("So your Total Ticket price is $", round((30 * 0.94) * tickets, 2))
    elif age == "adult":
        print("Same price for Adult: $", 30 * tickets)
    else:
        print("Invalid age category entered!")

elif seats == "normal":
    print("---------------------------------------------------")
    print()
    print("Normal Seat")
    if age == "toddler":
        print("It's free for Toddlers: $0!")
    elif age == "kid":
        print("Your Total Ticket price is $", (10 - 5) * tickets)
    elif age == "senior citizen":
        print("Your Total Ticket price is $", (10 - 2) * tickets)
    elif age == "adult":
        print("Same price for Adult: $", 10 * tickets)
    else:
        print("Invalid age category entered!")

else:
    print("Please enter the correct seat information!")
