def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount if applicable.
    If discount is less than 20%, then nno discount is applied.
    """

    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price

try:

    # To get the user input
    price = float(input("Enter the original price: "))
    discount_percent = float(input("Enter the discount rate (as a percentage): "))

    # Call the function to calculate the final price
    final_price = calculate_discount(price, discount_percent)


    # Output
    if discount_percent >= 20:
        print(f"Discount applied! final price is: ${final_price:.2f}")
    else:
        print(f"No discount applied. price stands: ${final_price:.2f}")

except ValueError:
    print("Invalid input. Please enter numeric values for price and discount rate.")


    