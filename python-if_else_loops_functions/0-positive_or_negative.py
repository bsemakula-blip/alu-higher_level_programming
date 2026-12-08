#!/usr/bin/env python3
import random
number = random.randint(-10, 10)

def main():
    if number < 0:
        result = "is negative"
    elif number > 0:
        result = "is positive"
    else:
        result = "is zero"

    print(f"{number} {result}")



main()
