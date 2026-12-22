#!/usr/bin/env python3
def print_last_digit(number):
    digit = abs(number) % 10
    print("{}".format(digit), end="")
    return digit

from print_last_digit import print_last_digit

for number in (98, -1024, -10):
    result = print_last_digit(number)
    print(" | returned:", result)

