print("="*30)
print("Shopping Bill Calculator")
print("="*30)

for i in range(3):
    product = input("\nwhat is the product name ? : ")
    price = int(input("what is the price of this product ? : "))
    quantity = int(input("how much quantity ? : "))
    
    total_bill = price * quantity
    discount =  total_bill*0.1
    print("\nProduct:", product)
    print("Original Bill = ", total_bill)
    
    if total_bill >= 5000:
      print("After Discount = ", discount) # 10% Discount 
      print("Final Bill = ", total_bill - discount)
    
    else:
      print("Final bill = ", total_bill)


    