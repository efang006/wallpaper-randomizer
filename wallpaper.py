#/usr/bin/env python3

import os
import subprocess
from pathlib import Path
import random

# path = Path("/home/keej/Downloads/test")
path = Path("/home/keej/Downloads/GIFs")
filelist = []

# Given a path, adds each individual file to filelist
def getFiles(path):
    for x in path.iterdir():
        file = path / x
        filelist.append(file)

# Returns the current wallpaper via awww query
def getCurrWallpaper():
    currWallpaper = subprocess.run(["awww", "query"], capture_output=True, text=True)
    return currWallpaper.stdout

def main():
    print(getCurrWallpaper())
    getFiles(path)
    pick = random.randrange(len(filelist))
    print(filelist[pick])
    subprocess.run(["awww", "img", filelist[pick]], capture_output = True)

if __name__ == '__main__':
    main()
