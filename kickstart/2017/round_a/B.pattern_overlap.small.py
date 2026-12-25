# https://zibada.guru/gcj/ks2017a/problems/#B
#
# A star can match between zero and four letters


class Solution():
    def __init__(self, p0, p1):
        self.p0 = p0.replace('*', '*'*4)
        self.p1 = p1.replace('*', '*'*4)

    def compute_dp(self, i0, i1):
        # index i0 of p0, index i1 of p1,
        # leading * can match k chars (k = -4,...,4)
        if self.dp[i0][i1] != None:
            return self.dp[i0][i1]
        if i0 == 0:
            self.dp[i0][i1] = not self.p1[:i1].replace('*', '')
            return self.dp[i0][i1]
        if i1 == 0:
            self.dp[i0][i1] = not self.p0[:i0].replace('*', '')
            return self.dp[i0][i1]

        # i != len(p0) and j != len(p1)
        if self.p0[i0-1] == '*' and self.p1[i1-1] != '*':
            self.dp[i0][i1] = self.compute_dp(
                i0-1, i1) or self.compute_dp(i0-1, i1-1)
        elif self.p1[i1-1] == '*' and self.p0[i0-1] != '*':
            self.dp[i0][i1] = self.compute_dp(
                i0, i1-1) or self.compute_dp(i0-1, i1-1)
        elif self.p0[i0-1] != '*' and self.p1[i1-1] != '*':
            self.dp[i0][i1] = (self.p0[i0-1] == self.p1[i1-1]
                               ) and self.compute_dp(i0-1, i1-1)
        else:
            self.dp[i0][i1] = self.compute_dp(
                i0, i1-1) or self.compute_dp(i0-1, i1-1) or self.compute_dp(i0-1, i1)
        return self.dp[i0][i1]

    def solve(self):
        # dp[i][j] represents whether p0[:i] and p1[:j] can match.
        self.dp = [[None for _ in range(len(self.p1) + 1)]
                   for _ in range(len(self.p0) + 1)]

        for i in range(len(self.p0) + 1):
            for j in range(len(self.p1) + 1):
                self.dp[i][j] = self.compute_dp(i, j)

        return self.dp[len(self.p0)][len(self.p1)]


if __name__ == '__main__':
    T = int(input())
    for t in range(T):
        p0 = input()
        p1 = input()
        print("Case #%d: %s" %
              (t + 1, "TRUE" if Solution(p0, p1).solve() else "FALSE"))
