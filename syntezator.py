import os
import winsound


def find_file(name):
    for subdir, dirs, files in os.walk('assets'):
        for file in files:
            filepath = subdir + os.sep + file
            if filepath.endswith(name):
                return filepath


def play(name):
    winsound.PlaySound(name, winsound.SND_FILENAME)
