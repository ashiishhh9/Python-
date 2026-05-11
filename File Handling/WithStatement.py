with open("Practice.txt", "wt") as fh:
    contents = fh.write("This is written from the with...")

print(contents)

with open("Practice2.txt", "xt") as fh:
    contents = fh.write("This is written from the with...By creating the new file named as Practice2.txt")

print(contents)


with open("Practice.txt", "rt") as fh:
    contents = fh.read()

print(contents)