# food delivery bill program (corrected one)

import math

# these values are same for every order
GST_RATE = 0.18
DELIVERY_FEE = 30.00
LOYALTY_DISCOUNT_RATE = 0.10


def get_non_negative_integer(prompt):
    # ask again and again till user give whole number 0 or more
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Please enter a whole number, such as 0 or 6.")
            continue

        if number < 0:
            print("The number cannot be negative.")
            continue

        return number


def get_non_negative_price(prompt):
    # ask again if price is minus, not number, nan or inf
    while True:
        try:
            price = float(input(prompt))
        except ValueError:
            print("Please enter a numeric price, such as 120 or 120.50.")
            continue

        # float() take nan and inf also but they are not real price
        if not math.isfinite(price):
            print("Please enter a finite price.")
            continue

        if price < 0:
            print("The price cannot be negative.")
            continue

        return price


def main():
    print("Food Delivery Bill")

    # how many items, need at least one
    item_count = get_non_negative_integer("How many food items? ")
    while item_count == 0:
        print("Please enter at least one food item.")
        item_count = get_non_negative_integer("How many food items? ")

    # save every item with its name and price
    items = []
    for number in range(1, item_count + 1):
        item_name = input(f"Name of item {number}: ").strip()
        while not item_name:
            print("The item name cannot be empty.")
            item_name = input(f"Name of item {number}: ").strip()

        item_price = get_non_negative_price(f"Price of {item_name} (Rs): ")
        items.append((item_name, item_price))

    # add all prices for subtotal
    subtotal = sum(price for _, price in items)

    # how many orders customer did before this
    previous_orders = get_non_negative_integer("Number of previous orders: ")

    # discount only when more than 5 orders
    if previous_orders > 5:
        discount = subtotal * LOYALTY_DISCOUNT_RATE
    else:
        discount = 0.0

    # first minus discount then count gst
    discounted_subtotal = subtotal - discount
    gst = discounted_subtotal * GST_RATE

    # add gst and delivery fee for final amount
    final_amount = discounted_subtotal + gst + DELIVERY_FEE

    # print the receipt
    print("\n" + "=" * 42)
    print("             FOOD DELIVERY RECEIPT")
    print("=" * 42)
    for item_name, item_price in items:
        print(f"{item_name:<28} Rs {item_price:>9.2f}")

    print("-" * 42)
    print(f"{'Subtotal':<28} Rs {subtotal:>9.2f}")
    # show discount line only when customer get discount
    if discount > 0:
        print(f"{'Loyalty discount':<28} -Rs {discount:>8.2f}")
    print(f"{'Subtotal after discount':<28} Rs {discounted_subtotal:>9.2f}")
    print(f"{'GST (18%)':<28} Rs {gst:>9.2f}")
    print(f"{'Delivery fee':<28} Rs {DELIVERY_FEE:>9.2f}")
    print("-" * 42)
    print(f"{'Final amount payable':<28} Rs {final_amount:>9.2f}")
    print("=" * 42)

    if discount == 0:
        print("No loyalty discount was applied.")
    else:
        print("A 10% loyalty discount was applied.")


if __name__ == "__main__":
    main()