#!/usr/bin/python3

from sys import argv


def main():
    num = len(argv) - 1
    total = 0
    for i in range(1, num + 1):
        total += int(argv[i])
    print(total)


if __name__ == "__main__":
    main()
