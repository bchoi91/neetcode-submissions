class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram = defaultdict(list)

        for word in strs:
            s = ''.join(sorted(word))
            anagram[s].append(word)
        
        return list(anagram.values())
