
# Extract digits
import re
text = "Order123ID456"

pattern = r"[0-9]+"  # r"\d+"
match = re.findall(pattern, text)
print(match)


# Extract words only
text1 = "Python3 is fun123"
pattern = r"[a-zA-Z]+"
match1 = re.findall(pattern, text1)
print(match1)

# Extract all words without any special and  numbers
text3= "Ashish123_Pant is#cool99 and Python3"
pattern = r"[a-zA-Z]+"
match3 = re.findall(pattern, text3)
print(match3)


# Full word with digit also
text2 = "Ashish_123"
pattern = r"\w+"
match2 = re.findall(pattern, text2)
print(match2)






