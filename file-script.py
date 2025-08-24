filename=input("Enter the name of the file:")
try:
 with open(filename, "r") as file: data=file.read() 
 print(data)
 newContent=input("Enter content that you want to add:")
 with open(filename, "r") as file: content=file.append(newContent)
 modifiedData=filename.read()
 print(modifiedData)

except FileNotFoundError:
 print("File not found")
except IOError:
 print("Cannot read file")
 

