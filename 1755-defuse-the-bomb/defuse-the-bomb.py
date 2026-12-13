class Solution(object):
    def decrypt(self, code, k):
        result = []
        n = len(code)
        result = [0] * n
        total = 0
        if(k == 0):
            return result
        elif k > 0:
            for i in range(1,k+1):
                total += code[i%n]
            result[0] = total
            for i in range(1,n):
                total += code[(i+k)%n]
                total -= code[i]
                result[i] = total
            return result
        else:
            k = -k
            for i in range(n-k,n):
                total += code[i]
            result[0] = total
            for i in range(1,n):
                total += code[i-1]
                total -= code[(i - k - 1 + n)%n]
                result[i] = total
            return result