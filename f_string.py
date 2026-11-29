# The expression f"{value:.2f}" displays value with exactly two digits after the decimal point.

# Inside the braces, each character has a specific role:

# The colon : introduces the format specification
# .2 selects two decimal places
# f selects fixed-point presentation, which displays the number in decimal notation.

# That means print(f"{12.5:.2f}") produces 12.50, while still leaving the initial value unchanged:

value = 12.5
print(f'{value:.2f}')

value1 = 12.3456
print(f'{value1:.2f}')

pi = 3.14
display = f'{pi:.2f}'
print(type(display))

# How round() Differs from F-String Formatting
# An expression like round(value, 2) gives you a numeric result you can use in further calculations.

value2 = 12.5
rounded_value = round(value2, 2)
formatted_value = f'{value2:.2f}'

print(rounded_value)
print(formatted_value)

total = 0.1 + 0.2
print(total)
print(f'{total:.2f}')