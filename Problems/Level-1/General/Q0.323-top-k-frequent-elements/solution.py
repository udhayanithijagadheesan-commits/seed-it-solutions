"""
Problem: Q0.323 - Top K Frequent Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-31
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
    n=int(input())
    arr=list(map(int,input().split()))
    k=int(input())
    freq={}
    for i in arr:
      if i in freq:
        freq[i]+=1
      else:
        freq[i]=1
    result=sorted(freq,key=lambda x:(-freq[x],x))
    print(*result[:k])
    pass

if __name__ == '__main__':
    main()
