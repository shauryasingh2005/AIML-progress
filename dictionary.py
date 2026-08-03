#********************************
# WHAT IS A DICTIONARY?
# A dictionary is a collection that stores data in "key-value" pairs.
# It is changeable (mutable) and does not allow duplicate keys.
# Think of it like a real-world dictionary: you look up a word (the key) 
# to find its meaning (the value). They are defined using curly braces {}.

# Defining a simple dictionary
intern = {
    "name": "Ravi",
    "company": "TCS",
    "role": "Developer"
}


# ACCESSING DICTIONARY
# You access the value by referring to its key name inside square brackets.
intern_name = intern["name"]
print(f"Name: {intern_name}")
# Output: Name: Ravi

# You can also use the .get() method (safer if the key might not exist)
intern_company = intern.get("company")
print(f"Company: {intern_company}")
# Output: Company: TCS


# LENGHT OF DICTIONARY
# Use the len() function to find out how many key-value pairs exist.
dict_length = len(intern)
print(f"Total key-value pairs: {dict_length}")
# Output: Total key-value pairs: 3


# ADDING NEW KEY-VALUE PAIR
# To add a new item, assign a value to a new key index.
intern["stipend"] = 15000
print(f"Updated dictionary: {intern}")
# Output: Updated dictionary: {'name': 'Ravi', 'company': 'TCS', 'role': 'Developer', 'stipend': 15000}


# LOOP THROUGH DICTIONARY
# By default, a standard 'for' loop goes through the keys.
# To get both keys and values, use the .items() method.
print("\nLooping through keys and values:")
for key, value in intern.items():
    print(f"{key}: {value}")

# Output:
# Looping through keys and values:
# name: Ravi
# company: TCS
# role: Developer
# stipend: 15000
#***********************************\