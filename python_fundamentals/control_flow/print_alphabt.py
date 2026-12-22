#!/usr/bin/env python3
from string import ascii_lowercase

letters = ''.join(letter for letter in ascii_lowercase if letter not in 'qe')
print('{}'.format(letters), end='')
