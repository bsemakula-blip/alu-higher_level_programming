#!/usr/bin/python3


def main():
    for i in range(100):
        if i == 99:
            print("{}".format(i))
        else:
            print("{:02}".format(i), end=", ")


if __name__ == "__main__":
    main()
