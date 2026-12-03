
def main():
    order = "roygbv"
    distance = 0
    position = 0

    with open("day2/input.txt", "r") as f:
        data = f.read().strip()

    for char in data:
        target = order.index(char)
        step = (target - position % 6) % 6
        distance += step or 6
        position += step or 6

    print(distance)


if __name__ == "__main__":
    main()
