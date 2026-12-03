from pathlib import Path


def solve(program):
    order = "roygbv"
    counts = [0] * len(order)
    for color in program:
        counts[order.index(color)] += 1

    position = 0
    distance = 0
    for _ in program:
        for step in range(len(order), 0, -1):
            target = (position + step) % len(order)
            if counts[target]:
                counts[target] -= 1
                distance += step
                position = target
                break

    return distance


if __name__ == "__main__":
    program = Path(__file__).with_name("input.txt").read_text().strip()
    print(solve(program))