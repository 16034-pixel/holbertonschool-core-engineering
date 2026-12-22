#!/usr/bin/env python3
from string import ascii_lowercase

print(''.join(letter for letter in ascii_lowercase if letter not in 'qe'))
