import random

def findPath(maze: list[list[int]], start: tuple[int, int], end: tuple[int, int], visited: set[tuple[int, int]] = None) -> list[tuple[int, int]] | None:
    if visited is None:
        visited = set()

    rows, cols = start
    if start == end:
        return [start]

    if (rows < 0 or cols < 0 or rows >= len(maze) or cols >= len(maze[0]) or maze[rows][cols] == 1 or (rows, cols) in visited):
        return None

    visited.add((rows, cols))

    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for nextRows, nextCols in directions:
        nextCell = (rows + nextRows, cols + nextCols)
        path = findPath(maze, nextCell, end, visited)
        if path is not None:
            return [start] + path

    return None


def generateMaze(rows: int, cols: int) -> list[list[int]]:
    return [[random.randint(0, 1) for _ in range(cols)] for _ in range(rows)]


def main() -> None:
        print("Введите размеры лабиринта (строки и столбцы):")
        rawRows = input()
        rawCols = input()

        if not rawRows.isdigit() or not rawCols.isdigit():
            print("Ошибка: размеры должны быть натуральными числами.")
            return 0;

        rows = int(rawRows)
        cols = int(rawCols)

        maze = generateMaze(rows, cols)

        print("Сгенерированный лабиринт:")
        for row in maze:
            print(row)

        print("Введите координаты старта (строку и столбец):")
        start = tuple(map(int, input().split()))
        print("Введите координаты выхода (строку и столбец):")
        end = tuple(map(int, input().split()))

        path = findPath(maze, start, end)

        if path is None:
            print("Пути нет.")
        else:
            print("Найден путь:")
            print(path)


if __name__ == "__main__":
    main()