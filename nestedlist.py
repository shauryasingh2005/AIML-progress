#NESTED LIST*******************************************************************************

# A 3x3 matrix represented as a nested list
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Scenario A: Accessing an entire inner list (the second row)
print(matrix[1])
# Output: [4, 5, 6]

# Scenario B: Accessing a specific element (row 2, column 3)
# matrix[1] gives [4, 5, 6], and [2] grabs the '6' from that list.
print(matrix[1][2])
# Output: 6
#************************************************************************************
dataset = [
    ["cat", "dog"],
    ["bird", "mouse"],
    ["lion", "tiger"]
]

# Iterating through the outer list
for row in dataset:
    print(row)

# Output:
# ['cat', 'dog']
# ['bird', 'mouse']
# ['lion', 'tiger']
#****************************************************************************************************
