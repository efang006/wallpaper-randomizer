#!/usr/bin/env python3

import os
import subprocess
from pathlib import Path
import random

path = Path("/home/keej/Downloads/GIFs")
filelist = []

def getFiles(path):
    print("Called getFiles()")
    for x in path.iterdir():
        file = path / x
        filelist.append(file)

def main():
    print("Starting wallpaper script: ")
    getFiles(path)
    pick = random.randrange(len(filelist))
    print(filelist[pick])
    subprocess.run(["awww", "img", filelist[pick]], capture_output = True)

if __name__ == '__main__':
    main()
