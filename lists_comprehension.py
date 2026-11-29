even_numbers = []
for num in range(21):
    if num % 2 ==0:
        even_numbers.append(num)

print(even_numbers)

# List comprehension allows you to create a new list in a single line by combining a loop and condition directly within square brackets.

even_numbers = [num for num in range(21) if num % 2 == 0]
print(even_numbers)

number = [1, 2, 3, 4, 5]
result = [(num, 'Even') if num % 2 == 0 else (num, 'Odd') for num in number]
print(result)

words = ['tree', 'sky', 'mountain', 'river', 'cloud', 'sun']

def is_long_word(words):
    return len(words) > 4

long_word = list(filter(is_long_word, words))
print(long_word)

celcius = [0, 10, 20, 30, 40]

def to_fahrenheit(temp):
    return (temp * 9/5) + 32

fahrenheit = list(map(to_fahrenheit, celcius))
print(fahrenheit)

num = [1, 2, 3, 4, 5]
total = sum(num)
print(total)


# You can also pass in an optional start argument which sets the initial value for the summation. Here is an updated example using the start argument as a positional argument:
print(sum(num, 1))
print(sum(num, start=10))