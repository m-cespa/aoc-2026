from collections import deque

with open('day5/input.txt', 'r') as f:
    codes = f.read().split(' ')

    def parse(s):
        match s[1:-1]:
            case 'oct': return lambda x: int(f'{x:o}')
            case 'bksp': return lambda x: x // 10
            case st if st.startswith('*'): 
                a = int(st[1:])
                return lambda x: x * a
            case st if st.startswith('/'):
                a = int(st[1:])
                return lambda x: x // a
            case st if st.isdigit(): return lambda x: 10 * x + int(st)
            case st if '->' in st:
                a, b = st.split('->')
                return lambda x: int(str(x).replace(a, b))

    def part_1(codes, steps):
        # brute force
        keys = [parse(s) for s in codes]
        curr = {0}

        for _ in range(steps):
            curr = {f(x) for f in keys for x in curr}

        return sum(curr)

    print(part_1(codes, 3))

    def part_2(codes, n):
        MAX_INT = 10**n - 1

        seen = set()
        queue = deque([0])
        keys = [parse(s) for s in codes]

        while len(queue) > 0:
            curr = queue.pop()
            if curr > MAX_INT:
                continue
            if curr in seen:
                continue

            seen.add(curr)
            for f in keys:
                queue.appendleft(f(curr))

        return sum(seen)

    print(part_2(codes, 4))




        

    