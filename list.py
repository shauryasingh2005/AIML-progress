#LIST(is ordered collection used to store multiple values in single variable also their values can be changed after creation)****************************************************************
employes=("erfe","refre","erfr","tgg")
print(employes[-1])


#LIST SLICING****************************************************************************************
dataset = [10, 20, 30, 40, 50, 60, 70, 80]

# Scenario A: Basic Slicing (index 2 up to, but not including, index 5)
print(dataset[2:5])
# Output: [30, 40, 50]

# Scenario B: Omitting indices (defaults to the very beginning or very end)
print(dataset[:3])   # First 3 elements  ,this is same as [0:3]
# Output: [10, 20, 30]

print(dataset[5:])   # From index 5 to the end
# Output: [60, 70, 80]

# Scenario C: Negative Indexing (crucial for grabbing the end of an unknown length list)
print(dataset[-3:])  # Last 3 elements
# Output: [60, 70, 80]

print(dataset[:-2])  # Everything EXCEPT the last 2 elements
# Output: [10, 20, 30, 40, 50, 60]

# Scenario D: Using 'step' (jumping elements)
print(dataset[::2])  # Every 2nd element
# Output: [10, 30, 50, 70]

print(dataset[::-1]) # Reverse the entire list (classic interview trick)
# Output: [80, 70, 60, 50, 40, 30, 20, 10]
#*****************************************************************************************************
#UPDATING ELEMENT OF STRING***************************************************************
labels = ["cat", "dog", "mouse", "bird"]

# Scenario A: Updating a single element
labels[1] = "wolf"
print(labels)
# Output: ['cat', 'wolf', 'mouse', 'bird']

# Scenario B: Updating a slice (replacing multiple elements at once)
labels[2:4] = ["eagle", "hawk"]
print(labels)
# Output: ['cat', 'wolf', 'eagle', 'hawk']
#*****************************************************************************************
#APPEND INSERT AND REMOVE*******************************************************************
labels = ["cat", "dog", "mouse", "bird"]

labels.append("elephant")

print(labels)
# Output: ['cat', 'dog', 'mouse', 'bird', 'elephant']
# .
# Let's insert "lion" at index 1 (between "cat" and "dog")
labels.insert(1, "lion")

print(labels)
# Output: ['cat', 'lion', 'dog', 'mouse', 'bird', 'elephant']

# Let's remove "mouse"
labels.remove("mouse")

print(labels)
# Output: ['cat', 'lion', 'dog', 'bird', 'elephant']
#**************************************************************************************
#SORITNG A LIST/REVERSING A LIST/ LENGHT OF LIST*********************************************
labels = ["cat", "dog", "mouse", "bird"]
labels.sort()
print(labels)
# Reverse the list in-place
labels.reverse()

print(labels)
# Output: ['bird', 'mouse', 'dog', 'cat']
total_elements = len(labels)

print(total_elements)