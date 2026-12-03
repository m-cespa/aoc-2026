from collections import Counter

with open('day1/input.txt', 'r') as f:
    lst = f.readlines()
    filt = lambda x: int(''.join([chara for chara in x if chara.isalnum()]))
    lst = [filt(ele) for ele in lst]

    count = Counter(lst)
    ids_sorted = sorted(count.items(), key=lambda x: x[1], reverse=True)
    print(ids_sorted[0][0] * ids_sorted[1][0] * ids_sorted[2][0])
    print(ids_sorted[-1][0] * ids_sorted[-2][0] * ids_sorted[-3][0])