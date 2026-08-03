#********************************
# WHAT IS A SET?
# A set is a collection that is unordered, unindexed, and unchangeable 
# (though you can add or remove items).
# The most important feature: SETS DO NOT ALLOW DUPLICATE VALUES.
# They are defined using curly braces {}, just like dictionaries, but without key-value pairs.

# Defining two simple sets
group_a = {"Infosys", "TCS", "Wipro"}
group_b = {"HCL", "TCS", "Accenture"}


# ADDING ELEMENTS TO A SET
# Use the .add() method to insert a single item.
group_a.add("Cognizant")
print(f"After adding: {group_a}")
# Output: {'Infosys', 'Cognizant', 'TCS', 'Wipro'} 
# Note: The output order will vary because sets are strictly unordered!


# REMOVING ELEMENTS FROM A SET
# Use the .remove() method. 
# (Warning: If the item does not exist, .remove() crashes the program. 
# If you want a safer option, use .discard(), which does nothing if the item is missing).
group_a.remove("Wipro")
print(f"After removing: {group_a}")
# Output: {'Infosys', 'Cognizant', 'TCS'}


# INTERSECTION OF SETS
# Intersection finds what is common. It returns a new set with ONLY the items present in BOTH sets.
# You can use the .intersection() method or the & operator.
common_companies = group_a.intersection(group_b)
print(f"Intersection (common items): {common_companies}")
# Output: Intersection (common items): {'TCS'}


# UNION OF SETS
# Union combines everything. It returns a new set with ALL items from BOTH sets.
# Any duplicates (like "TCS") are automatically stripped out.
# You can use the .union() method or the | operator.
all_companies = group_a.union(group_b)
print(f"Union (all unique items): {all_companies}")
# Output: Union (all unique items): {'HCL', 'Infosys', 'Cognizant', 'TCS', 'Accenture'}
#***********************************\