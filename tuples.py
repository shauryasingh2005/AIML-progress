#********************************
# WHAT IS A TUPLE?
# A tuple is a collection of items that is ordered and unchangeable (immutable). 
# Once a tuple is created, you cannot add, remove, or modify its elements. 
# They are defined using parentheses ().

# Defining a simple tuple
fruits = ("apple", "banana", "cherry")


# LENGHT OF TUPLE
# Use the built-in len() function to find out how many items are inside.
num_fruits = len(fruits)
print(f"Total fruits: {num_fruits}")
# Output: Total fruits: 3


# TUPLE INDEXING
# Access elements using their position. Indexing starts at 0.
first_fruit = fruits[0]
print(f"First fruit: {first_fruit}")
# Output: First fruit: apple

# Negative indexing grabs elements starting from the end (-1 is the last item).
last_fruit = fruits[-1]
print(f"Last fruit: {last_fruit}")
# Output: Last fruit: cherry

# If you attempted: fruits[0] = "mango"
# Python would crash with a TypeError because tuples are immutable.


# LOOP THORUGH TUPLE
# Use a standard 'for' loop to iterate over each item sequentially.
print("Looping through elements:")
for fruit in fruits:
    print(fruit)

# Output:
# Looping through elements:
# apple
# banana
# cherry
#***********************************\