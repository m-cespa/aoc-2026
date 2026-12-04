with open('day3/input.txt', 'r') as f:
    arr = []
    for line in f:
        arr.append(list(line[:-1]))

    m, n = len(arr), len(arr[0])

    # PART 1

    def count_squares(i, j):
        count = 0
        max_side = min(m - i - 1, n - j - 1)

        for k in range(1, max_side):
            if arr[i + k][j] == '#' and arr[i][j + k] == '#' and arr[i + k][j + k] == '#':
                count += 1

        return count

    count = 0
    for i in range(m-1):
        for j in range(n-1):
            if arr[i][j] == '.':
                continue

            count += count_squares(i, j)

    print(count)

    # PART 2

    def check(vector, root):
        i = root[0] + vector[0]
        j = root[1] + vector[1]
        if not ((0 <= i < m) and (0 <= j < n)):
            return False
        return arr[i][j] == '#'

    def count_squares_any(i, j):
        count = 0
        # search bottom-left quadrant from (i, j)
        # construct vector (a, b) and rotate it
        for a in range(1, n - i):
            for b in range(-j, 1):
                vector_1 = (a, b)
                if check(vector_1, (i, j)):
                    # search for 90° rotated correspondent
                    vector_2 = (-b, a)
                    if check(vector_2, (i, j)):
                        vector_3 = (a - b, b + a)
                        if check(vector_3, (i, j)):
                            count += 1

        return count

    count = 0
    for i in range(m-1):
        for j in range(n-1):
            if arr[i][j] == '.':
                continue

            count += count_squares_any(i, j)

    print(count)