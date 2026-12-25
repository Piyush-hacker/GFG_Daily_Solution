class Solution:
    def power(self, x, y, p):
        res = 1
        x = x % p

        while y > 0:
            if y & 1:
                res = (res * x) % p

            y = y >> 1
            x = (x * x) % p

        return res

    def findNthTerm(self, n: int, arr: list[int]) -> int:
        MOD = 1000000007
        k = len(arr)

        if n < k:
            return arr[n] % MOD

        window = [0] * k
        prod = 1

        for i in range(k):
            window[i] = arr[i] % MOD
            prod = (prod * window[i]) % MOD

        current = prod
        front = 0

        for i in range(k, n):
            oldest = window[front]

            inv = self.power(oldest, MOD - 2, MOD)

            prod = (prod * inv) % MOD
            prod = (prod * current) % MOD

            window[front] = current
            front = (front + 1) % k

            current = prod

        return current