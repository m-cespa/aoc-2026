with open('day4/input.txt', 'r') as f:
    codes = []
    for line in f:
        codes.append(list(line[:-1]))

    # PART 1

    def match(code, pattern, m):
        # check that two strings are the same
        # ? marks a wild-card
        for i in range(m):
            if code[i] == '?':
                continue
            if pattern[i] == '?':
                pattern[i] = code[i] # mutate the wild-card in the pattern
                continue
            if code[i] != pattern[i]:
                return False, None

        return True, pattern

    def check(code, pattern, m, n):
        for i in range(0, n, m):
            length = n - i if (i + m > n) else m
            success, new_pattern = match(code[i:i+length], pattern[:length], length)
            if not success:
                return False
            pattern = new_pattern

        return True

    def find_min_pattern(code):
        # we can stop the search as soon as we get a match
        # first match is minimum length pattern
        n = len(code)
        for m in range(1, n+1):
            pattern = code[:m]
            if check(code, pattern, m, n):
                return m

    total = sum([find_min_pattern(c) for c in codes])
    print(total)

    # PART 2
    long_code = [ele for sub_code in codes for ele in sub_code]
    print(find_min_pattern(long_code))



