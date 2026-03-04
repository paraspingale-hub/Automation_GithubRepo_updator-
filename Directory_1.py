#in this code we try to access the files from the targeted folder(directory)
#printing the filenames and total count

from pathlib import Path
import os


content = os.listdir(Path("/Users/paraspingale/Desktop/lb"))


iCount = 0
for files in content:
    print(files)
    iCount= iCount + 1
    
    
    
print(iCount)
    
   




    


