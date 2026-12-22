#!/usr/bin/env python3
def uppercase(str):
    result = ''
    for character in str:
        code = ord(character)
        if ord('a') <= code <= ord('z'):
            character = chr(code - (ord('a') - ord('A')))
        result += character
    print(result)

print(uppercase('Hello World!'))  # Output: HELLO WORLD!
