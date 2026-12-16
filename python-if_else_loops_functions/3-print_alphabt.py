#!/usr/bin/python3


def main():
    start = 96
    while start < 122:
        start += 1
        if start != 113 and start != 101:
            print("{:c}".format(start), end="")

if __name__ == "__main__":
    main()     
