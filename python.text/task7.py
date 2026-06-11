import os
# Create File
with open ("employee.txt","w") as f:
    f.write("Rahul\n")
    f.write("Priya\n")
    f.write("Rohan\n")
    
# Read file
print("Original File:")
with open("employee.txt","r") as f:
    print(f.read())
    
# Append File
with open("employee.txt","a") as f:
   f.write("Sneha\n")
   f.write("Amit\n")
   
# Read Updated File
print("Updated File:")
with open("employee.txt","r") as f:
    print(f.read())
    
# Delete File
os.remove("employee.txt")

# Verify deletion
if not os.path.exists("employee.txt"):
    print("File deleted Successfully")
else:
    print("file still exists")