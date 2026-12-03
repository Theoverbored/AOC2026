from pathlib import Path


def count_squares(data):
    rows = data.splitlines()
    trees = [{column for column, cell in enumerate(row) if cell == "#"}
             for row in rows]
    width = max(map(len, rows))
    count = 0

    for top in range(len(rows)):
        for side in range(1, min(width, len(rows) - top)):
            bottom = top + side
            count += sum(
                column + side in trees[top]
                and column in trees[bottom]
                and column + side in trees[bottom]
                for column in trees[top]
                if column + side < width
            )

    return count


if __name__ == "__main__":
    data = Path(__file__).with_name("input.txt").read_text().strip()
    print(count_squares(data))
