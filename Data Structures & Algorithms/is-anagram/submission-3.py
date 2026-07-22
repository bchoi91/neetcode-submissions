class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_sort = "".join(sorted(s))
        t_sort = "".join(sorted(t))

        for i in range(len(s)):
            if s_sort[i] != t_sort[i]:
                return False

        return True

