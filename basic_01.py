print("hello123")

age=30
name="ARTIFICIAL INTELLIGENCE"
sal=50000.50
print(age)
print (name)
print(sal)
print(type(age))
print(type(name))
print(type(sal))


#STRING INDEXING
print(name[0])
print(name[-1])#negative index start from end
print(name[-2])


#STRING SLICING******************************************
print(name[0:10])#starts from 0 and ends before index 10 and spaces count as characters
print(name[11:15])
print(name[10:0])#no output as PYTHON BY DEFAULT MOVE FROM LEFT TO RIGHT 


#STRING LENGTH*******************************************
print(len(name))#everything counts as character even spaces and special symbols


#STRING METHODS*******************************
print(name.upper())  #all capital
print(name.lower())  #all small letter
print(name.title())  #first letter of each word capital  Artificial Intelligence
print(name.capitalize())  #only first word first letter caps  Artificial intelligence

#********************************************************************************************
text = "abracadabra"

# Scenario A: Basic count
print(text.count("a"))  
# Output: 5

# Scenario B: Bounded count (using start and end indices)
# Only looks at text[0:5] -> "abrac"
print(text.count("a", 0, 5))  
# Output: 2

# Scenario C: The Overlap Trap (CRITICAL PITFALL)
# count() strictly looks for NON-overlapping matches.
trick_string = "ababa"
print(trick_string.count("aba")) 
# Output: 1. (It finds the first "aba", leaving "ba", which does not match).

#******************************************************************************************
text = "machine learning is learning"

# Scenario A: Basic find (First occurrence)
print(text.find("learning"))  
# Output: 8

# Scenario B: Bounded find (Searching after a specific index)
# Start searching from index 10
print(text.find("learning", 10))  
# Output: 20

# Scenario C: Substring not found
print(text.find("AI"))  
# Output: -1 (Avoids crashing your program, unlike the .index() method which throws a ValueError).

# Scenario D: Getting the last occurrence
# Use rfind() to search from the right side.
print(text.rfind("learning")) 
# Output: 20

#*******************************************************************************************************


print(name.replace("ARTIFICIAL","HUMAN"))

#********************************************************************
#STRING FORMATTING*******************************************
print(f"{name} is going to be be at the {text}")             
#************************************************************

#\t  \n*****************
print("ai\ngotohell")
print("ai\tilu ")



