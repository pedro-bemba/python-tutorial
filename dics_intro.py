# In Python, dictionaries are built-in data structures that store collections of key-value pairs. They work very similarly to real dictionaries, where you search for a word to find its corresponding meaning.

# Example Code

# dictionary = {
#     key1: value1,
#     key2: value2
# }

pizza = {
    'name': 'Margherita Pizza',
    'price': 8.99,
    'calories_per_slice': 250,
    'toppins': ['tomato sauce', 'mozzarella cheese', 'basil leaves']
}

pizza1 = dict([('name', 'Margherita'), ('price', 8.9), ('calories_per_slice', 250), ('toppins', ['tomato sauce', 'mozzarella cheese', 'basil leaves'])])

# Accessing Dictionary Values
print(pizza['name'])  # Output: Margherita

# Updating Dictionary Values
pizza['price'] = 9.99

# Dictionary Methods

# The .get() method retrieves the value associated with a key. It's similar to the bracket notation that we just used, but its advantage is that you can set a default value, so you won't get an error if the key doesn't exist:
# dictionary.get(key, default)

pizza.get('toppins', [])  # Output: ['tomato sauce', 'mozzarella cheese', 'basil leaves']

# The .keys() and .values() methods return a view object with all the keys and values in the dictionary, respectively:
pizza.keys()  # Output: dict_keys(['name', 'price', 'calories_per_slice', 'toppins'])
pizza.values()  # Output: dict_values(['Margherita Pizza', 9.99, 250, ['tomato sauce', 'mozzarella cheese', 'basil leaves']

# The .items() method returns a view object with all the key-value pairs in the dictionary, including both the keys and the values:
pizza.items()  # Output: dict_items([('name', 'Margherita Pizza'), ('price', 9.99), ('calories_per_slice', 250), ('toppins', ['tomato sauce', 'mozzarella cheese', 'basil leaves'])])

# The .clear() method removes all the key-value pairs from the dictionary:
pizza.clear()  # Output: {}

# The .pop() method removes the key-value pair with the key that you specify as the first argument and returns its value. If the key doesn't exist, it returns the default value that you specify as the second argument. If the key doesn't exist and you don't pass a default value, a KeyError is raised: