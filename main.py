import os
import winsound
from dataclasses import replace

from syntezator import *

if __name__ == '__main__':
    text = input('give prompt')

    text = text.lower().replace('ą', 'a').replace('ę', 'e').replace('ć', 'c').replace('ł','l').replace('ó', 'o').replace('ż','z').replace('ń', 'n').replace('ś','s').replace('.','').replace(',','')

    tokens = text.split()

    print(tokens)

    name = ''

    for t in tokens:

        file_name = find_file(name+'.wav')
        print(file_name)
        print (name)
        if file_name is not None:
            play(file_name)
            name = t
        else:
            if name == '':
                name = t
            else:
                name = '_'.join((name, t))






