
def main():
    counts = {}
    with open("day1/input.txt", "r") as f:
        data = f.read()
    for line in data.splitlines():
        if line not in counts:
            counts[line] = 0
        counts[line] += 1

    top_three = sorted(counts.items(),
                       key=lambda item: item[1], reverse=True)[:3]
    product = 1
    for line, _ in top_three:
        product *= int(line)
    print(product)


if __name__ == "__main__":
    main()
