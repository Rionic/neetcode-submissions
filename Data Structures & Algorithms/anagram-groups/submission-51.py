class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # anagram: [list of words which are anagrams]
        anagrams = defaultdict(list)


        for s in strs:
            # how to check for anagram..
            # a=0, b=1, etc
            word = [0] * 26

            for c in s:
                word[ord(c) - ord('a')] += 1

            anagrams[tuple(word)].append(s)

        res = []

        # for anas in anagrams.values():
        #     res.append(anas)

        return list(anagrams.values())
