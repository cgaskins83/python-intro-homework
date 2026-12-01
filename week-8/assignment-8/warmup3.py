
file_path = "../data/missing.txt"

try:
    with open(file_path , "r") as file: 
        content = file.read()
except FileNotFoundError:
        print(f"Your file {file_path} was not found.")
else: 
    print(f"File {file_path} was found")        

