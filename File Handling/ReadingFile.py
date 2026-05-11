# read()   -> It will read the whole content of the file
# readline()  -> It will read the firstline of the text

file_handler = open("file.txt","rt")

# Reads the contents of the file
contenr = file_handler.read()
content = file_handler.read(5)  # It will read first 5 character of the file

# Readline()
content1 = file_handler.readline()


file_handler.close()

print(contenr)