import time

def countdown_timer():
  print("\n" + "=" * 36)
  print("\n       Countdown Timer ")
  print("\n" + "=" * 36)
  
  try:
    timer = int(input("\n Enter time in seconds: "))
    for i in range (timer, 0,-1):
      print(i)
      time.sleep(1)
    print("Times's up !")
    
    print("\n" + "=" * 36)
    print("\n  Countdown Timer is Ended")
    print("\n" + "=" * 36)
 
  except ValueError:
    print("Please Enter seconds time in numbers only ! , other charecters are not allowed . ")



countdown_timer()