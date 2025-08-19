def calculate_discount(price, discount_percent):
    new_price = price #initializing price value
    if discount_percent >= 20: #when discount is 20% or more
        new_price = price * (1 - discount_percent / 100) #calculating the discounted price 
    return new_price
#prompt user to enter price and discount percent
price = int(input("Enter item price: "))
discount = input("Enter discount percent (%) value: ")
if discount == "":
  print(f'Price = {price} when discount percent is not applied.')
else:
    calculated_price = calculate_discount(price, int(discount))
    print(f'Final price after applying discount of {discount}% = {calculated_price}')