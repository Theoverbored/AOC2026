if __name__ == "__main__":
    with open("test.txt", "r") as f:
        lines = f.read().splitlines()

    dial = 50
    password = 0

    for line in lines:
        d = line[0]
        num = int(line[1:])
        start = dial

        if d == "R":
            wraps = (start + num) // 100
            password += wraps

            dial = (start + num) % 100

        else:
            if num > start:
                wraps = (num - start + 99) // 100
                password += wraps

            dial = (start - num) % 100

    print(password)
