"""Food delivery bill program for Section D, Step 1."""

# These values stay the same for every order.
GST_RATE = 0.18
DELIVERY_FEE = 30.00
LOYALTY_DISCOUNT_RATE = 0.10


def get_non_negative_integer(prompt):
    """Keep asking until the user enters a whole number zero or above."""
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
    """Keep asking until the user enters a numeric price zero or above."""
    while True:
        try:
            price = float(input(prompt))
        except ValueError:
            print("Please enter a numeric price, such as 120 or 120.50.")
            continue

        if price < 0:
            print("The price cannot be negative.")
            continue

        return price


def main():
    print("Food Delivery Bill")

    # Ask how many items are in the order. Require at least one item.
    item_count = get_non_negative_integer("How many food items? ")
    while item_count == 0:
        print("Please enter at least one food item.")
        item_count = get_non_negative_integer("How many food items? ")

    # Store each item as a pair: its name and its price.
    items = []
    for number in range(1, item_count + 1):
        item_name = input(f"Name of item {number}: ").strip()
        while not item_name:
            print("The item name cannot be empty.")
            item_name = input(f"Name of item {number}: ").strip()

        item_price = get_non_negative_price(f"Price of {item_name} (Rs): ")
        items.append((item_name, item_price))

    # Add all item prices to get the subtotal.
    subtotal = sum(price for _, price in items)

    # Ask how many orders the customer placed before this one.
    previous_orders = get_non_negative_integer("Number of previous orders: ")

    # Apply the loyalty discount only when previous orders are more than 5.
    if previous_orders > 5:
        discount = subtotal * LOYALTY_DISCOUNT_RATE
    else:
        discount = 0.0

    # GST is calculated after subtracting the loyalty discount.
    discounted_subtotal = subtotal - discount
    gst = discounted_subtotal * GST_RATE

    # Add GST and the flat delivery fee to get the final amount.
    final_amount = discounted_subtotal + gst + DELIVERY_FEE

    # Print a receipt with each item and every part of the bill.
    print("\n" + "=" * 42)
    print("             FOOD DELIVERY RECEIPT")
    print("=" * 42)
    for item_name, item_price in items:
        print(f"{item_name:<28} Rs {item_price:>9.2f}")

    print("-" * 42)
    print(f"{'Subtotal':<28} Rs {subtotal:>9.2f}")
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