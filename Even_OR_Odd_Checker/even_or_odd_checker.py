def Even_or_Odd_Checker():
  print("=" * 35)
  print("Welcome to Even or Odd Checker. ")
  print("=" * 35)

  while True:
    user_input = input("\nEnter Number to check if it's Even or Odd (or 'q' to quit):\n ")

    if user_input.lower() == 'q':
      break # Exit the loop if user types 'q'

    try:
      
      Number = int(user_input) # Attempt to convert to integer
      if Number % 2 == 0:
        print(f"The Number {Number} is Even")
      
      else: # If not even, it must be odd (for integer input)
        print(f"The Number {Number} is Odd")
      print("=" * 35) # Print separator after each check
    
    
    except ValueError:
      print("Please Enter a Valid Number or 'q' to quit. Other characters are not allowed.")

  print("\n" + "=" * 45)
  print("\nThe program is Ended ! , Thank you for using.")
  print("\n" + "=" * 45)

Even_or_Odd_Checker()