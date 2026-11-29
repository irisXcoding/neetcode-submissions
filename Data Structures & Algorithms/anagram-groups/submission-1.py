from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        _dict = defaultdict(list)
        for word in strs:
            alpha_list = [0]*26
            for c in word:
                alpha_list[ord(c)-ord('a')]+=1
            alpha_list = [str(item) for item in alpha_list]
            res = "#".join(alpha_list)
            _dict[res].append(word)
        res_list = []
        for _, v in _dict.items():
            res_list.append(v)
        return res_list