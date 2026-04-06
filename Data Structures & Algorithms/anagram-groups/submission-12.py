class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramy = defaultdict(list)
        
        for slowo in strs:
            klucz = "".join(sorted(slowo))
            anagramy[klucz].append(slowo)

        return list(anagramy.values())

        