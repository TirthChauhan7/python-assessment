"""Section C: Food Delivery Order Management Console."""

import json
from pathlib import Path

# orders file stay in same folder as this code
ORDERS_FILE = Path(__file__).with_name("orders.json")


class Order:
    # this number make id like ORD0001, ORD0002
    next_number = 1

    def __init__(self, name, items, total, status="Pending", order_id=None):
        # old order already have id, new order need one
        if order_id:
            self.order_id = str(order_id)
        else:
            self.order_id = f"ORD{Order.next_number:04d}"
            Order.next_number += 1

        self.customer_name = name
        self.items = items
        self.total_amount = total
        self.status = status

    # change order into dictionary so we can save it
    def to_dict(self):
        return {
            "order_id": self.order_id,
            "customer_name": self.customer_name,
            "items": self.items,
            "total_amount": self.total_amount,
            "status": self.status,
        }

    # make order back from saved data
    @classmethod
    def from_dict(cls, data):
        items = data.get("items", [])
        if not isinstance(items, list):
            items = []

        # some data have "customer" and not "customer_name"
        name = data.get("customer_name", data.get("customer", "Unknown"))

        return cls(
            str(name),
            [str(item) for item in items],
            float(data.get("total_amount", 0)),
            str(data.get("status", "Pending")),
            data.get("order_id"),
        )


def set_next_order_number(orders):
    # find biggest id so same id not come again
    highest = 0
    for order in orders:
        order_id = order.order_id.upper()
        if order_id.startswith("ORD") and order_id[3:].isdigit():
            highest = max(highest, int(order_id[3:]))

    Order.next_number = highest + 1


# read old orders when program start
def load_orders():
    try:
        with ORDERS_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        # first time there is no file, it is ok
        print("No saved orders yet, starting fresh.")
        return []
    except json.JSONDecodeError:
        print("orders.json has invalid JSON, starting with an empty list.")
        return []
    except OSError as error:
        print(f"Couldn't read the orders file: {error}")
        return []

    if not isinstance(data, list):
        print("orders.json is in the wrong format, starting with an empty list.")
        return []

    orders = []
    for record in data:
        if not isinstance(record, dict):
            continue
        try:
            orders.append(Order.from_dict(record))
        except (TypeError, ValueError):
            print("Skipped a bad order record.")

    set_next_order_number(orders)
    return orders


# write all orders in the file
def save_orders(orders):
    with ORDERS_FILE.open("w", encoding="utf-8") as file:
        json.dump([order.to_dict() for order in orders], file, indent=4)


def find_order(orders, order_id):
    # small or capital letter both work
    for order in orders:
        if order.order_id.casefold() == order_id.casefold():
            return order
    return None


# take details from user and make new order
def place_order(orders):
    name = input("Customer name: ").strip()
    if not name:
        print("Name can't be empty.")
        return

    text = input("Enter items separated by commas: ")
    items = [item.strip() for item in text.split(",") if item.strip()]
    if not items:
        print("You need at least one item.")
        return

    try:
        total = float(input("Total amount in Rs: "))
    except ValueError:
        print("That's not a number, order not saved.")
        return

    if total < 0:
        print("Total can't be negative, order not saved.")
        return

    order = Order(name, items, total)
    orders.append(order)

    try:
        save_orders(orders)
    except OSError as error:
        orders.pop()  # not saved so remove it
        print(f"Couldn't save the order: {error}")
        return

    print(f"Order {order.order_id} saved!")


# show all orders like a table
def view_orders(orders):
    if not orders:
        print("No orders yet.")
        return

    line = "=" * 88
    print("\n" + line)
    print("ALL FOOD DELIVERY ORDERS")
    print(line)
    print(f"{'Order ID':<12} {'Customer':<22} {'Item Count':>10} {'Total':>14}  Status")
    print("-" * 88)

    for order in orders:
        status = order.status
        # add stars so we can see delivered one
        if status.casefold() == "delivered":
            status = f"*** {status.upper()} ***"

        print(
            f"{order.order_id:<12} {order.customer_name:<22.22} "
            f"{len(order.items):>10} Rs {order.total_amount:>10.2f}  {status}"
        )

    print(line)


# search one order by id
def search_order(orders):
    order = find_order(orders, input("Enter order ID to search: ").strip())
    if order is None:
        print("Couldn't find an order with that ID.")
        return

    print(f"\nOrder ID: {order.order_id}")
    print(f"Customer: {order.customer_name}")
    print(f"Items: {', '.join(order.items)}")
    print(f"Item count: {len(order.items)}")
    print(f"Total: Rs {order.total_amount:.2f}")
    print(f"Status: {order.status}")


# change status to delivered
def mark_order_delivered(orders):
    order = find_order(orders, input("Enter order ID to mark delivered: ").strip())
    if order is None:
        print("Couldn't find an order with that ID.")
        return

    if order.status.casefold() == "delivered":
        print("This order is already delivered.")
        return

    old_status = order.status
    order.status = "Delivered"

    try:
        save_orders(orders)
    except OSError as error:
        order.status = old_status  # save fail so keep old status
        print(f"Couldn't save the change: {error}")
        return

    print(f"Order {order.order_id} marked as Delivered.")


# menu run again and again until we press 0
def main():
    orders = load_orders()

    while True:
        print("\n===== FOOD DELIVERY ORDER CONSOLE =====")
        print("1. Place new order")
        print("2. View all orders")
        print("3. Search order by ID")
        print("4. Mark order as Delivered")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            place_order(orders)
        elif choice == "2":
            view_orders(orders)
        elif choice == "3":
            search_order(orders)
        elif choice == "4":
            mark_order_delivered(orders)
        elif choice == "0":
            print("Bye!")
            break
        else:
            print("Please choose 1, 2, 3, 4, or 0.")


if __name__ == "__main__":
    main()