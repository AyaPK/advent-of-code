from collections import Counter
import math
ids = [int(x.strip()) for x in open('input.txt', 'r').readlines()]

print(math.prod(i for i, _ in Counter(ids).most_common()[:3]))
print(math.prod(i for i, _ in Counter(ids).most_common()[::-1][:3]))