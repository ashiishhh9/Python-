# Changing case
# .upper() , .lower() , .title() , .capitalize()

text = "hello world"
print(text.upper())  # Output: "HELLO WORLD"
print(text.lower())  # Output: "hello world"
print(text.title())  # Output: "Hello World"
print(text.capitalize())  # Output: "Hello world"

print()

# # Removing Whitespaces
# # .strip() , .lstrip() , .rstrip()
text0 = "  hello world  "
print(text0.strip())  # Output: "hello world"
print(text0.lstrip()) # Output: "hello world  "
print(text0.rstrip()) # Output: "  hello world"

print ()

# Finding and Replacing
# .find() , .replace()
text1 = "Python is fun"
print(text1.find("is"))   # Output: 7 index
print(text1.replace("fun", "awesome"))  # Output: "Python is awesome"

print ()

# # Splitting and Joining
# # .split() , .join()
text2 = "apple,banana,orange"
fruits = text2.split(",")
print(fruits)  # Output: ['apple', 'banana', 'orange']

new_text = " - ".join(fruits)
print(new_text)  # Output: "apple - banana - orange"

print ()

# # Checking String Properties
# # .isalpha(), .isdigit(), .isalnum(), .isspace()
text3 = "Python123"
print(text3.isalpha())  # Output: False
print(text3.isdigit())  # Output: False
print(text3.isalnum())  # Output: True
print(text3.isspace())  # Output: False

print ()

# Starting and Ending with
# .startswith() , .endswith()
s1 = "We are learning Python"
print(s1.startswith("Python"))  # False
print(s1.endswith("Python"))    # True
