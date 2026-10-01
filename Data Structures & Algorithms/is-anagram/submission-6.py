class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        anagram = dict()
        for letter in s:
            if letter in anagram:
                anagram[letter] += 1
                continue
            anagram[letter] = 1

        for letter in t:
            if letter not in anagram:
                return False
            elif anagram[letter] - 1 < 0:
                return False
            else:
                anagram[letter] -= 1
                continue

        if sum(anagram.values()) != 0:
            return False
            
        return True
            