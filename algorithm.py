'''
This is the algorithm used to track numbers in the sudoku game.
'''

from random import sample
from pprint import pprint

base = 3
side = base * base

row_base = range(base)


def shuffle(s):
    return sample(s, len(s))

def pattern(r, c):
    return (base * (r % base) + r // base + c) % side

rows = [g * base + r for g in shuffle(row_base) for r in shuffle(row_base)]
cols = [g * base + c for g in shuffle(row_base) for c in shuffle(row_base)]
nums = shuffle(range(1, base * base + 1))

grid = [[nums[pattern(r, c)] for c in cols] for r in rows]

pprint(grid)