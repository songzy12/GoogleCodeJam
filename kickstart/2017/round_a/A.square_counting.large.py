# https://zibada.guru/gcj/ks2017a/problems/#A
#
# \sum_{s=1}^{\min(R, C)} s * (R - s + 1) * (C - s + 1)

MOD = 1000000007


def sum1(N):
    # return \sum_{i=1}^N i
    return N*(N+1)//2


def sum2(N):
    # return \sum_{i=1}^N i^2
    return N*(N+1)*(2*N+1)//6


def sum3(N):
    # return \sum_{i=1}^N i^3
    return sum1(N)*sum1(N)


def solve(R, C):
    ans = sum3(R) - (R+C+2)*sum2(R) + (R+1)*(C+1)*sum1(R)
    return ans % MOD


if __name__ == "__main__":
    T = int(input())
    for t in range(T):
        R, C = map(int, input().split())
        if R > C:
            R, C = C, R
        # R rows and C columns of dots, thus R-1 rows and C-1 columns of squares
        print("Case #%d: %d" % (t + 1, solve(R - 1, C - 1)))
