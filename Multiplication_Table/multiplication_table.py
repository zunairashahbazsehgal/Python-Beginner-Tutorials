# Multiplication Table

def multiplication_table():
  try:
     print("\n" + "=" * 35)
     print("      Multiplication Table")
     print("=" * 35)
     
     number = int(input("\nEnter Table Of: "))
     for i in range(1, 11):
        print(f"{number} x {i} = {number * i}")

  except ValueError:
    print("\nPlease enter a number only. Other characters are not allowed!")

  print("\n" + "=" * 35)
  print("The program ended. Thank you for using it!")
  print("=" * 35)

multiplication_table()