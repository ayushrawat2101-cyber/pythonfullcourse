import os

path = '/' # apna directory path yaha likho

contents = os.listdir(path)

print("Directory contents are:")
for item in contents:
    print(item)