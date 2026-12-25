def Reverse(No):
    Rev = 0

    while No > 0:
        Digit = No % 10
        Rev = Rev * 10 + Digit
        No = No // 10

    print("Reverse:", Rev)


def main():
    No = int(input("Enter number: "))
    Reverse(No)


if __name__ == "__main__":
    main()