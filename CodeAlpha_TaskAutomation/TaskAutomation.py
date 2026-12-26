#_____TASK-3 CODE ALPHA INTERNSHP____
#_____TASK AUTOMATION WITH PYTHON____

import os
import shutil

#Source and Destination folders

source_folder = "Source"
destination_folder = "Destination"

#Create destination folder if it does not exist

if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Move all JPJ Files
count = 0

for file in os.listdir(source_folder):
    if file.lower().endswith(".jpg"):
        source_path = os.path.join(source_folder,file)
        destination_path = os.path.join(destination_folder,file)

        shutil.move(source_path, destination_path)
        count = count + 1

print("JPG File Automation Completed!")
print("Total JPG files moved:", count)
