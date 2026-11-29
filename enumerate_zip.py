languages = ['Spanish', 'English', 'Russian', 'Chinese']
index = 0

for language in languages:
    # print(f'Index {index} and language {language}')
    index +=1

# Using the enumerate() Function
# While that works, an easier way to do that is by using the enumerate() function. The enumerate() function keeps track of the index for an iterable and returns an enumerate object.

# print(list(enumerate(languages)))

# for index, language in enumerate(languages):
    # print(f'Index {index} and Language {language}')

# The enumerate() function also accepts an optional start argument that specifies the starting value for the count. If this argument is omitted, then the count will begin at 0. Here is an example of using the optional start argument:

# for index, language in enumerate(languages, 1):
    # print(f'Index {index} and Language {language}')

# Using the zip() Function
# So far we've only been iterating over one list. But what if you need to iterate over multiple iterables in parallel? Well, you can use the zip() function for that, which combines lists into pairs of elements and returns an iterator of tuples.

devs = ['Kevin', 'Jess', 'Tom']
ids = [1, 2, 3]

# print(list(zip(devs, ids)))

for name, dev_id in zip(devs, ids):
    print(f'Name: {name}')
    print(f'ID: {dev_id}')