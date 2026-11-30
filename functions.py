functions.py
# Self-assessment:
# 1. The first bug identified in this AI-assisted session was the missing colon
#    in the count loop. Codex found it while inspecting the starter file, before
#    I completed the solo trace with print() or a rubber duck. I asked AI for help
#    before testing my independent debugging instincts, so this attempt does not
#    show how well I can debug alone. I should try tracing values myself first.
# 2. apply_discount(price, tier) takes a numeric price and a tier name. It reduces
#    the price by 15%, 10%, or 5% for gold, silver, or bronze, and returns the
#    reduced price. Any other tier returns the original price.
# 3. AI disclosure: I used Codex to inspect the broken starter, explain the bugs,
#    and help assemble this script. Seeing how each bug affected execution helped
#    connect causes to results, but AI also did much of the debugging for me. I
#    need to practice tracing problems independently to build that skill.
# --- Exercise 1 ---
def calculate_tax(price, rate):
    return price * rate
print(f"Tax on $100 at 7%: ${calculate_tax(100, 0.07):.2f}")
print(f"Tax on $250 at 8%: ${calculate_tax(250, 0.08):.2f}")
# --- Exercise 2 ---
def apply_discount(price, tier):
    if tier == "gold":
        discount_rate = 0.15
    elif tier == "silver":
        discount_rate = 0.10
    elif tier == "bronze":
        discount_rate = 0.05
    else:
        discount_rate = 0
    return price * (1 - discount_rate)
for tier in ("gold", "silver", "bronze", "none"):
    print(f"{tier + ':' :<8}${apply_discount(200, tier):.2f}")
# --- Exercise 3 ---
def final_price(price, tier, tax_rate):
    discounted_price = apply_discount(price, tier)
    tax = calculate_tax(discounted_price, tax_rate)
    return discounted_price + tax
gold_discounted_price = apply_discount(200, "gold")
print(f"After gold discount: ${gold_discounted_price:.2f}")
print(f"After tax: ${gold_discounted_price + calculate_tax(gold_discounted_price, 0.07):.2f}")
print(f'final_price(200, "gold", 0.07) = ${final_price(200, "gold", 0.07):.2f}')
# --- Exercise 4 ---
orders = [(200, "gold"), (150, "silver"), (80, "bronze"), (500, "none")]
for price, tier in orders:
    total = final_price(price, tier, 0.07)
    print(f"Price: ${price} | Tier: {tier} | Final: ${total:.2f}")
# --- Exercise 5 ---
# Fix 1: Add each sale to the running total. `total = sale` replaced the previous
# value on every iteration, so it kept only the last sale.
sales = [120, 80, 250, 175, 90]
total = 0
for sale in sales:
    total += sale
print(f"Total: ${total:.2f}")
# Fix 2: Add the missing colon after the for statement so Python can start its
# indented loop body.
count = 0
for sale in sales:
    count += 1
print(f"Count: {count}")
# Fix 3: Use `<` instead of `<=`; valid list indexes stop at len(sales) - 1.
i = 0
while i < len(sales):
    print(f"Sale: ${sales[i]:.2f}")
    i += 1
# --- Exercise 6 ---
x = 100  # global variable
def double_it():
    # This assignment creates a local x. It does not change the global x above.
    x = 999
    return x * 2
print(x)            # Prints 100: the global x.
print(double_it())  # Prints 1998: the local x (999) multiplied by 2.
print(x)            # Prints 100 again: double_it did not change the global x.