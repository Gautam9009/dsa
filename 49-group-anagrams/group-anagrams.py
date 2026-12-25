class Solution(object):
    def groupAnagrams(self, strs):
        Dict = {}
        for word in strs:
            key = ''.join(sorted(word))

            if key not in Dict:
                Dict[key] = []

            Dict[key].append(word)
        return list(Dict.values())