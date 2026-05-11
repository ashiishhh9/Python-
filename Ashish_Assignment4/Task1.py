try:
    with open("sample.txt", "w") as file:
        file.write("This is a sample text file.\n")
        file.write("It contains multiple lines.\n")

    with open("sample.txt", "r") as file:
        print("Reading file content:")

        line_number = 1
        for line in file:
            print("Line", line_number, ":", line)
            line_number += 1

except:
    print("Error: The file 'sample.txt' was not found.")