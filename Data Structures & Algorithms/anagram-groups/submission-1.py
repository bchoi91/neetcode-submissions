class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = dict()
        for str_sort in strs:
            sorted_word = "".join(sorted(str_sort))
            if sorted_word in anagrams:
                anagrams[sorted_word].append(str_sort)
            else:
                anagrams[sorted_word] = [str_sort]

        return list(anagrams.values())