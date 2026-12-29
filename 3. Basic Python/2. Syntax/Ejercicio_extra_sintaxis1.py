price = float(input("Enter the price of the item: "))

if price < 100:
    discount = price * 0.02
    final_price = price - discount
    print(f"The final price of the item after a 2% discount is: ${final_price}")

else:
    discount = price * 0.1
    final_price = price - discount
    print(f"The final price of the item after a 10% discount is: ${final_price}")
