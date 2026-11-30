inventory.py
# Reflection 1: One surprising feature of Python lists is that methods such as append() and sort() change the existing list. Negative indexes and slices also make it easy to select items from either end of a list.
# Reflection 2: In a class sales activity, a list could store each day's sales so I could calculate an average or select high-sales days with a loop. When new data arrives, the same code can repeat those steps faster and with fewer manual spreadsheet edits.

# Exercise 1:
inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print("Exercise 1: Build the list")
print(inventory)
print("Number of items:", len(inventory))


# Exercise 2:
print("\nExercise 2: Index practice")
middle_index = len(inventory) // 2
print("First item:", inventory[0])
print("Last item:", inventory[-1])
print("Middle item:", inventory[middle_index])


# Exercise 3:
print("\nExercise 3: Slicing")
print("First three:", inventory[:3])
print("Last two:", inventory[-2:])
print("Every other item:", inventory[::2])


# Exercise 4:
print("\nExercise 4: Modify the list")
inventory.append("envelope")
print("After append:", inventory)

inventory.remove("tape")
print("After removing tape:", inventory)

inventory.sort()
print("After sorting:", inventory)


# Exercise 5:
print("\nExercise 5: Tuple comparison")
coords = (40.7128, -74.0060)
try:
    coords[0] = 99
except TypeError:
    print("Tuples are useful for coordinates because their values stay unchanged.")
print("Original coordinates:", coords)


# Exercise 6:
print("\nExercise 6: Average of a list of sales")
sales = [100, 250, 75, 480, 200]
total_sales = sum(sales)
sales_count = len(sales)
average_sales = total_sales / sales_count
print("Total:", total_sales)
print("Count:", sales_count)
print("Average:", average_sales)
print("Best:", max(sales))
print("Worst:", min(sales))


# Exercise 7:
print("\nExercise 7: Discounted prices")
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []
for price in prices:
    discounted.append(round(price * 0.90, 2))
print("Original prices:", prices)
print("Discounted prices:", discounted)


# Exercise 8:
print("\nExercise 8: Filter above threshold")
sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []
for day_sales in sales:
    if day_sales > 300:
        high_sales.append(day_sales)

high_sales_average = sum(high_sales) / len(high_sales)
print("High sales:", high_sales)
print("Count:", len(high_sales))
print(f"Average: {high_sales_average:.2f}")