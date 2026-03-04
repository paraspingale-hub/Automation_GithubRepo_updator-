#in this code we try to access the files from the targeted folder(directory)
#open a text file and wrtie and read from it 


from pathlib import Path
import os

# reading part 
f = open("FileName.txt" , "r" , -1)
content = f.read()
print(content)
f.close()

#writing part and append the text content

f = open("FileName.txt" , "a")
update_content = f.write("....")






    


