#!/usr/bin/python3


def main():
    start = 96
    while start < 122:
        start += 1
        print("{:c}".format(start), end="")

if __name__ == "__main__":
    main()
