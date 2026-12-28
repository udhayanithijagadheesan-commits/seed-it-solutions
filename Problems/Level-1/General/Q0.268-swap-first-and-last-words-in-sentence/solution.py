"""
Problem: Q0.268 - Swap First and Last Words in Sentence
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-28
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
    s=input()
    words=s.split()
    words[0], words[-1]=words[-1],words[0]
    print(" ".join(words))
    pass

if __name__ == '__main__':
    main()
