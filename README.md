# Purpose

The purpose of this program is to parse through a directory of GIFs/images and to set them as the wallpaper. It should shuffle through the entire directory and transition through each image within a determined time.

## Methodology

Start with a basic Python script that invokes a terminal command to change the wallpaper. View wallpaper.py for more details. Then, within `.config/systemd/user', I created two files: wallpaper-randomizer.service and wallpaper-randomizer.timer. The service file tells the PC to execute the file using 'python'. The timer file then determines the intervals in which the service file is executed.
