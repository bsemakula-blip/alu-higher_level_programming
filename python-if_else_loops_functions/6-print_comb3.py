#!/usr/bin/python3


def main():
    for i in range (100):
        if i // 10 < i % 10:
            if i == 89:
                print(f"{i}")
            else:
                print("{:02}".format(i), end=", ")


if __name__ == "__main__":
    main()
