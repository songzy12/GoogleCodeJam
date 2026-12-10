# https://zibada.guru/gcj/ks2017a/problems/#A
#
# Four points:
# 1. (i, 0)
# 2. (0, j)
# 3. (i+j, i)
# 4. (j, i+j)
# Here i \in [0, R], j \in [1, C]
#
# Then for a given (i, j), the four points form a square.
# The number of such squares is [R-(i+j)+1] * [C-(i+j)+1]
# Here (i,j) needs to satisfy 1 <= i+j <= min(R, C)
#
# Then we just sum it up over all valid (i, j) pairs.
#
# Another observation is that we can treat (i+j) as a single variable s.
# For a given s, the number of valid (i, j) pairs is s: i can be 0, 1, ..., s-1 and j = s-i.
#
# Then the total number of squares is the sum over all s of s * (R-s+1) * (C-s+1).
# Here s is still in the range [1, min(R, C)]
#
# Certainly, you can given a O(1) solution using the formula for the sum of the first n natural numbers.
# But it is fine for now as this O(min(R, C)) solution is already good enough.

MOD = 1000000007


def solve(R, C):

    ans = 0
    for s in range(1, min(R, C) + 1):
        ans += s * (R - s + 1) * (C - s + 1)
        ans %= MOD
    return ans


if __name__ == "__main__":
    T = int(input())
    for t in range(T):
        R, C = map(int, input().split())
        print("Case #%d: %d" % (t + 1, solve(R - 1, C - 1)))
