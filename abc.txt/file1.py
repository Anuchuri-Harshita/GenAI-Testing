# step 1: open file
# file = open("file.txt","a")

# f=open("xyz.txt","w")
# f.write("hello there!")
# f.close()

# step 2: reading content
# print(file.read())

# print(file.readline(),file.readline(),file.readline())

# file.write("Hello World..this is gen ai testing class...this text file is for file handling\n")

# for i in range(5):
#     print(file.readline())

# step 3 : closing file
# file.close()
# if file.closed:
#     print("File is closed")
# else:
#   print("File is not closed")

import os
#operation on folder/directory
#create directory
os.mkdir("abc1.txt")
#to create multiple directories
# for i in range(10):
#     os.mkdir(f"abc%d" % i)
#to remove those multiple directories
# for i in range(10):
#      os.rmdir(f"abc%d" % i)

#to rename a directory
#os.rename("old_name", "new_name")
os.rename("abc1.txt", "pqr1.txt")
