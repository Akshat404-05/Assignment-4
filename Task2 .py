user_text = input("Enter text to write to the file: ")
with open("output.txt", "wt") as file_create:
    file_create.write(user_text + "\n")
    file_create.close()
print("Data succesfully written to output.txt")

additional_text = input("Enter additional text to append: ")
with open("output.txt", "a") as file_append:
    file_append.write(additional_text + "\n")
    file_append.close()
print("Data succesfully appended")

print("Final content of output.txt: ")
try:
    with open("output.txt","r") as file_read:
        for line in file_read:
            print(line.strip())

except:
    print("Error: The file 'output.txt' was not found.")
