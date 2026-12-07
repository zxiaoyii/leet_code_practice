class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        l = r = 0
        for c in s:
            if c == '(':
                l += 1
            elif c == ')':
                if l > 0:
                    l -= 1
                else:
                    r += 1

        def is_valid(t):
            cnt = 0
            for c in t:
                if c == '(':
                    cnt += 1
                elif c == ')':
                    cnt -= 1
                    if cnt < 0:
                        return False
            return cnt == 0

        res = []

        def dfs(t, start, l, r):
            if l == 0 and r == 0:
                if is_valid(t):
                    res.append(t)
                return 
            
            for i in range(start, len(t)):
                if i > start and t[i] == t[i - 1]:
                    continue
                if l + r > len(t) - i: # 剩余字符不够删除
                    break

                nxt = t[:i] + t[i + 1:]
                if t[i] == '(' and l > 0:
                    dfs(nxt, i , l - 1, r)
                elif t[i] == ')' and r > 0:
                    dfs(nxt, i, l, r - 1)
        dfs(s, 0, l, r)
        return res
        