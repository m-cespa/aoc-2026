from collections import Counter
from itertools import permutations

with open('day2/input.txt', 'r') as f:
    pattern = list('roygbv')
    code = list(f.read()[:-1])

    # PART 1

    # nested dict: dist_dict['r']['r'] = 6
    # first key is waypoint you are at, second key is instruction
    dist_dict = {key: {} for key in pattern}
    for i, k1 in enumerate(pattern):
        for j, k2 in enumerate(pattern):
            if i >= j:
                dist = 6 - (i - j)
            else:
                dist = j - i
            dist_dict[k1][k2] = dist

    print(dist_dict)

    total_dist = 0
    for i, key in enumerate(code):
        if i == 0:
            total_dist += dist_dict['r'][key] # start on 'r'
        else:
            total_dist += dist_dict[code[i-1]][key]

    print(total_dist)

    # PART 2

    perms = list(permutations(pattern))

    count = Counter(code)
    max_dist = 0

    def eval_perm(p):
        d = 0
        for i, key in enumerate(p):
            if i == 0:
                d += dist_dict['r'][key] # first move
                d += dist_dict[key][key] * (count[key] - 1) # repeated moves
            else:
                d += dist_dict[p[i-1]][key] # first move
                d += dist_dict[key][key] * (count[key] - 1) # repeated moves
        return d

    for p in perms:
        dist = eval_perm(p)
        max_dist = max(dist, max_dist)

    print(max_dist)




    
    