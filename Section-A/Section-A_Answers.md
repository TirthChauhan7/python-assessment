Section A — Concept Application

## A1 — Data types and price accuracy

**Question:** Identify the correct Python data type for the order total, delivery distance, payment method, and restaurant availability value. Explain why storing Rs 499.50 as an integer could make a 10% discount calculation inaccurate.

**Answer:** I will use float for order total and delivery distance because they can have decimal values. Payment method will be str and restaurant availability will be bool. If we store Rs 499.50 as an integer, it becomes 499 and we lose 50 paise. Then the 10% discount is Rs 49.90, but the correct discount is Rs 49.95.

## A2 — Dictionary and list of tuples

**Question:** Compare looking up a dish price by name in a list of tuples and in a dictionary. Which gives faster and more readable access, and what is one limitation of the list-of-tuples approach?

**Answer:** A dictionary is faster and easier to read because we can use the dish name as a key and get the price directly. In a list of tuples, we usually have to check the items one by one until we find the dish. We also need to remember which position has the name and which has the price.

## A3 — Named function and lambda

**Question:** Explain why a named function defined with `def` suits the multi-condition delivery fee logic. Give one situation in the same app where a lambda would be a better choice.

**Answer:** A named function defined with `def` is a better fit for the delivery fee because the calculation has several conditions. Keeping those rules in a named function makes the code easier to read, test, and update. A lambda could be useful for a short, one-line task such as sorting menu items by price.

## A4 — Saving and loading JSON

**Question:** Describe how to write one order dictionary to a JSON file and read it back. What exception occurs if the file does not exist at read time, and how should the program handle that on its first run?

**Answer:** First I will import the json module. I will open the file in write mode using with open() and save the order dictionary with json.dump(). To read it back, I will open the file in read mode and use json.load(). If the file does not exist, Python gives FileNotFoundError. On the first run, the program can catch this error and start with an empty order list.

## A5 — Rider class and OOP principles

**Question:** Explain why a class is a better design for the rider system than separate variables or a plain dictionary. Identify and explain two OOP principles the class uses.

**Answer:** A `Rider` class suits this system because it keeps each rider’s details together with the actions they can perform, such as assigning and completing a delivery. Encapsulation groups the rider’s data and methods so that updates to the rider’s status happen in one place. Abstraction lets the rest of the program use a method such as `complete_delivery()` without needing to manage every internal change itself.

## A6 — Handling invalid numeric input

**Question:** Explain how to use a `try`–`except` block when the user enters text instead of a number. Name the exception to catch and describe how the program can ask again instead of terminating.

**Answer:** I will put the number conversion inside a try block. If the user types text like "two hundred", Python raises ValueError, and I will catch it in the except block. Then the program shows an error message and asks again using a loop, so it does not stop.