file_create = open("sample.txt", "w")
file_create.write("This is a sample text file\n")
file_create.write("It contains multiple lines\n")
file_create.close()

try:
    file_read = open("sample.txt", "r")
    print("Reading file contents: ")
    count = 1
    for line in file_read:
        print("Line", count, ":", line.strip())
        count += 1
    file_read.close()

except:
    print("Error:The file 'sample.txt' was not found.")