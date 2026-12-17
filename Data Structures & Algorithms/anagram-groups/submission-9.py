class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # create set map
        set_map = {}
        
        for sub_str in strs:
            anagram_map = [0 for i in range(26)]
            for s in sub_str:
                anagram_map[ord(s)-97]+=1
            if tuple(anagram_map) in set_map:
                set_map[tuple(anagram_map)].append(sub_str)
            else:
                set_map[tuple(anagram_map)] = [sub_str]
            #print(anagram_map)
        #print(set_map)
        return list(set_map.values())
        