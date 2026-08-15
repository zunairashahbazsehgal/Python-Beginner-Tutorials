def Prime_Number_Checker():
  print("\n=========== Prime Number Checker ===========\n")
  try:
    Num = int(input("Enter Number to checkit it's prime or not ?:  "))

    if Num < 2:
      print("The Number is not prime .")
      return  # stop the entire function

    for i in range(2, Num):
        if Num % i == 0:
           print("The Number is not prime .")
           return # stop the entire function
        print("The Number is prime .")

  except ValueError:
   print("Please Enter Numbers only !")

Prime_Number_Checker()