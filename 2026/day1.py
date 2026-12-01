from collections import Counter
import math
ids = [int(x.strip()) for x in open('input.txt', 'r').readlines()]

def find_most(nums: list[int]) -> list[int]:
    x = Counter(nums)
    y = x.most_common()[::-1][:3]
    print(y)
    return [i[0] for i in y]

print(math.prod(find_most(ids)))
