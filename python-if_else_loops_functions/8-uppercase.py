#!/usr/bin/python3


def uppercase(str):
    for letter in str:
        code = ord(letter)
        if 97 <= code <= 122:   
            code = code - 32
        print("{:c}".format(code), end="")
    print()
    
        
