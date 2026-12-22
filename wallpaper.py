#!/usr/bin/env python3

import os
import subprocess
from pathlib import Path
import random
import sys # Access to passed arguments

# =================================
# Initiators
# =================================

# Set home directory
home = Path.home()

# Confirms that a argument was passed. If not, selects a default folder to pick from.
if(len(sys.argv) < 2): path = home / "Pictures" / "Wallpaper"
else: path = Path(sys.argv[1]) # sys.argv[0] is the Python file itself
filelist = []

# =================================
# Helper Functions
# =================================

# getFiles(): Given a path, adds each individual file to filelist
def getFiles(path): 
    for x in path.rglob("*"):
        if(x.is_file() & (x.suffix in {".jpg", ".png", ".gif"})):
            file = path / x
            # print(file)
            filelist.append(file)

# getCurrWallpaper(): Returns the current wallpaper via awww query and formats to match Path() call
def getCurrWallpaper():
    currWallpaper = subprocess.run(["awww", "query"], capture_output=True, text=True)
    return Path(currWallpaper.stdout.partition("image:")[2].strip())

# =================================
# Main
# =================================

def main():
    getFiles(path) # Parses through files given a directory and appends to filelist[]
    
    pick = random.randrange(len(filelist)) # Randomly selects an index within the directory

    # Repicks a photo from filelist[] if equivalent to current wallpaper
    while(filelist[pick] == getCurrWallpaper()):
        pick = random.randrange(len(filelist))

    # print(filelist[pick])
    subprocess.run(["awww", "img", filelist[pick]], capture_output = True)

if __name__ == '__main__':
    main()
